"""amend 실습을 실행하고, 실제 출력을 docs/troubleshooting-log.md에 기록한다.

사용: python tools/practice_amend.py 내_GitHub_아이디 ["실제 참여자와 역할"]
다른 사람이나 AI가 대신 실행했다면 두 번째 값에 사실대로 적는다.
자기 feature 브랜치에서 실행한다. 마지막에 push까지 한다.
"""
import subprocess
import sys
from pathlib import Path

LOG = Path(__file__).resolve().parent.parent / "docs" / "troubleshooting-log.md"
TITLE = "## 시나리오: git commit --amend"
shown = []


def git(*args: str, show: bool = True) -> str:
    r = subprocess.run(["git", *args], cwd=LOG.parent.parent, capture_output=True, text=True, encoding="utf-8")
    out = (r.stdout + r.stderr).strip()
    if show:
        text = "$ git " + " ".join(f'"{a}"' if " " in a else a for a in args) + "\n" + out
        shown.append(text)
        print(text + "\n")
    if r.returncode:
        raise SystemExit(f"멈췄습니다. 이 화면을 캡처해 두세요.\n{out}")
    return out


def main() -> None:
    if len(sys.argv) not in (2, 3):
        raise SystemExit(__doc__)
    me = sys.argv[1]
    if not git("branch", "--show-current", show=False).startswith("feature/"):
        raise SystemExit("feature/ 브랜치로 이동한 뒤 실행하세요.")
    if git("status", "--porcelain", show=False):
        raise SystemExit("커밋하지 않은 변경이 있습니다. 먼저 정리하세요.")
    text = LOG.read_text(encoding="utf-8")
    start = text.index(TITLE)
    end = text.index("\n## 시나리오:", start + 1)
    section = text[start:end]
    if "이름과 역할: 작성 필요" not in section:
        raise SystemExit("이미 기록한 실습입니다.")

    who = "이름과 역할: " + (sys.argv[2] if len(sys.argv) == 3 else f"{me} (명령 실행, 결과 확인)")
    section = section.replace("이름과 역할: 작성 필요", who)
    LOG.write_text(text[:start] + section + text[end:], encoding="utf-8")
    git("add", "docs/troubleshooting-log.md", show=False)
    git("commit", "-m", "docs: amend 실습 참여자 추기")
    git("log", "--oneline", "-2")
    old = git("rev-parse", "--short", "HEAD", show=False)
    git("commit", "--amend", "-m", "docs: amend 실습 참여자 추가")
    git("log", "--oneline", "-2")
    new = git("rev-parse", "--short", "HEAD", show=False)

    record = f"""{TITLE} (최근 커밋 메시지 수정)

이 기록은 `tools/practice_amend.py`로 실행한 실제 출력입니다. 설명은 AI 도움을 받아 썼습니다.

### 참여자
- {who}

### 상황
- 커밋 메시지에 `추가`를 `추기`로 잘못 적었습니다. 연습을 위해 일부러 낸 오타이고, 아직 push하기 전입니다.

### 실행한 명령과 출력

```txt
{chr(10).join(shown)}
```

### 결과
- 무엇이 어떻게 해결됐는지: 메시지가 고쳐졌고 커밋 번호가 `{old}`에서 `{new}`로 바뀌었습니다. 커밋을 고친 것이 아니라 새 커밋으로 바꿔치기한 것입니다.
- 주의할 점: 이미 push한 커밋에 쓰면 원격 기록과 어긋나 강제 푸시가 필요해집니다. 그 커밋을 받아 간 팀원의 기록과도 달라지므로 push하기 전에만 씁니다.

### 이 방법을 고른 이유
- 방금 한 커밋의 메시지만 틀렸고 push 전이라서, 수정용 커밋을 하나 더 만드는 것보다 기록이 깔끔합니다.
"""
    LOG.write_text(text[:start] + record + text[end:], encoding="utf-8")
    git("add", "docs/troubleshooting-log.md", show=False)
    git("commit", "-m", "docs: amend 실습 결과 기록", show=False)
    git("push", "-u", "origin", "HEAD", show=False)
    print(f"완료! 커밋 번호: {old} -> {new}. 기록을 저장하고 push했습니다.")


if __name__ == "__main__":
    main()
