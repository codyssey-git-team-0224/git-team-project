"""제출 전에 미션 최소 기준을 채웠는지 점검한다.

사용: python tools/check_submission.py 소유자/저장소 아이디1 아이디2 아이디3
공개 저장소만 된다. 비공개 저장소나 요청 한도 초과는 환경 변수 GITHUB_TOKEN이 필요하다.
개수와 형식만 확인하므로 리뷰와 기록의 내용은 사람이 읽어 봐야 한다.
"""
import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ["README.md", "SUBMISSION.md", "docs/CONTRIBUTING.md", "docs/conflict-resolution.md",
        "docs/troubleshooting-log.md", "docs/git-log.txt"]
VAGUE = re.compile(r"^(?:\w+(?:\([^)]*\))?:\s*)?(update|fix|temp|wip|final|bug ?fix|edit file|test|수정|업데이트)\W*$", re.I)
PRAISE = re.compile(r"^(lgtm|looks good( to me)?|good|nice|ok|좋아요|좋습니다|굿|최고예요|확인했습니다|\W)*$", re.I)


def get(path: str) -> list:
    """목록 API를 끝 페이지까지 읽는다."""
    items, page = [], 1
    while True:
        url = f"https://api.github.com{path}{'&' if '?' in path else '?'}per_page=100&page={page}"
        req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json", "User-Agent": "check"})
        if os.environ.get("GITHUB_TOKEN"):
            req.add_header("Authorization", "Bearer " + os.environ["GITHUB_TOKEN"])
        with urllib.request.urlopen(req, timeout=30) as r:
            data = json.load(r)
        items += data
        if len(data) < 100:
            return items
        page += 1


def login(item: dict) -> str:
    return ((item.get("user") or {}).get("login") or "").lower()


def number(url: str) -> int:
    return int(url.rsplit("/", 1)[1])


def check(repo: str, members: list[str], fetch=get) -> list[tuple[bool, str]]:
    members = [m.lower().lstrip("@") for m in members]
    out = [(3 <= len(set(members)) <= 5, f"팀원 3~5명 (지금 {len(set(members))}명)")]
    base = f"/repos/{repo}"
    prs = [p for p in fetch(f"{base}/pulls?state=all&base=main") if p["merged_at"]]
    inline = fetch(f"{base}/pulls/comments")
    talk = fetch(f"{base}/issues/comments")
    merged = dict.fromkeys(members, 0)
    reviewed = {m: set() for m in members}
    applied = dict.fromkeys(members, 0)
    src = dict.fromkeys(members, 0)

    for p in sorted(prs, key=lambda p: p["number"]):
        n, author, body = p["number"], login(p), p["body"] or ""
        reviews = [r for r in fetch(f"{base}/pulls/{n}/reviews") if r["state"] != "PENDING"]
        commits = fetch(f"{base}/pulls/{n}/commits")
        notes = [(login(c), c["body"], c["created_at"]) for c in inline if number(c["pull_request_url"]) == n]
        notes += [(login(c), c["body"], c["created_at"]) for c in talk if number(c["issue_url"]) == n]
        notes += [(login(r), r["body"] or "", r["submitted_at"]) for r in reviews]
        real = sorted(t for who, text, t in notes if who != author and who in members and not PRAISE.match(text.strip()))
        answered = bool(real) and (
            any(who == author and text.strip() and t > real[0] for who, text, t in notes)
            or any(c["commit"]["committer"]["date"] > real[0] for c in commits))
        if author in merged:
            merged[author] += 1
            applied[author] += answered
            src[author] += any(f["filename"].startswith("src/") for f in fetch(f"{base}/pulls/{n}/files"))
        for r in reviews:
            if login(r) in reviewed and login(r) != author:
                reviewed[login(r)].add(n)

        bad = []
        if not p["head"]["ref"].startswith("feature/"):
            bad.append("브랜치 이름이 feature/로 시작하지 않음")
        if not re.search(r"\b(close[sd]?|fix(e[sd])?|resolve[sd]?):?\s+#\d+", body, re.I):
            bad.append("Closes #번호 없음")
        for word in ("What", "Why", "How"):
            m = re.search(rf"^#+[^\n]*\b{word}\b[^\n]*\n(.*?)(?=^#|\Z)", body, re.I | re.M | re.S)
            if not m or not re.search(r"\w", re.sub(r"<!--.*?-->|\[[ x]\]", "", m[1], flags=re.S)):
                bad.append(f"{word} 내용 없음")
        if not any(r["state"] == "APPROVED" and login(r) != author for r in reviews):
            bad.append("승인 없음")
        if not real:
            bad.append("실질적인 리뷰 코멘트 없음")
        elif not answered:
            bad.append("리뷰 뒤 답글이나 수정 없음")
        for c in commits:
            title = c["commit"]["message"].split("\n")[0]
            if VAGUE.match(title):
                bad.append(f"의미 없는 커밋 메시지: {title}")
        out.append((not bad, f"PR #{n} ({author})" + (": " + ", ".join(bad) if bad else "")))

    for m in members:
        out += [(merged[m] >= 2, f"{m}: 병합된 PR {merged[m]}/2"),
                (len(reviewed[m]) >= 2, f"{m}: 다른 사람 PR 리뷰 {len(reviewed[m])}/2"),
                (applied[m] >= 1, f"{m}: 리뷰에 답하거나 고친 PR {applied[m]}/1"),
                (src[m] >= 1, f"{m}: src 폴더를 바꾼 PR {src[m]}/1")]
    return out


def check_files(root: Path = ROOT) -> list[tuple[bool, str]]:
    out = []
    for name in DOCS:
        f = root / name
        if not f.exists():
            out.append((False, f"{name}: 파일 없음"))
            continue
        left = f.read_text(encoding="utf-8", errors="replace").count("작성 필요")
        out.append((not left, f"{name}" + (f": '작성 필요' {left}곳 남음" if left else "")))
    return out


def main() -> int:
    if len(sys.argv) < 3 or "/" not in sys.argv[1]:
        print(__doc__)
        return 2
    results = check_files()
    try:
        results += check(sys.argv[1], sys.argv[2:])
    except urllib.error.HTTPError as e:
        hint = {404: "저장소 이름이 틀렸거나 비공개입니다.", 403: "요청 한도를 넘었거나 접근이 막혔습니다. 1시간 뒤 다시 하세요.",
                429: "요청 한도를 넘었습니다. 1시간 뒤 다시 하세요."}
        print(f"GitHub에서 읽지 못했습니다({e.code}).", hint.get(e.code, ""))
        return 2
    except urllib.error.URLError as e:
        print("인터넷 연결을 확인하세요:", e.reason)
        return 2
    for ok, text in results:
        print("[통과]" if ok else "[부족]", text)
    bad = sum(not ok for ok, _ in results)
    print(f"\n부족한 항목 {bad}개" if bad else "\n자동으로 확인할 수 있는 항목을 모두 채웠습니다.")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
