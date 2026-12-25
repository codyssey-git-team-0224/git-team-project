# 미션 진행 순서

팀원 모두가 이 문서를 보면서 같은 단계를 함께 진행합니다. **3단계는 반드시 모두 같은 시점에 맞춰야** 충돌 실습이 됩니다.

명령은 Windows PowerShell 기준입니다. 태블릿이나 브라우저로 한다면 아래 [Codespaces로 할 때](#codespaces로-할-때)를 먼저 봅니다. 예시의 `kim`은 자기 이름(영어 소문자)으로 바꿉니다.

## Codespaces로 할 때

저장소에서 **Code → Codespaces → Create codespace on main**을 누르면 브라우저에서 VS Code가 열립니다. Git과 파이썬이 들어 있고 GitHub 로그인도 되어 있어 2단계는 건너뜁니다.
`git`과 `python` 명령은 그대로 쓰고, 아래만 바꿉니다.

| 안내서 명령 | Codespaces |
|---|---|
| `cd "$HOME\Downloads\..."` | 필요 없음 (이미 저장소 폴더) |
| `notepad README.md` | `code README.md` |
| `notepad src\kim_utils.py` | `code src/kim_utils.py` |
| `Set-Content src\mistake.txt "wrong"` | `echo "wrong" > src/mistake.txt` |

- 붙여넣기는 `Ctrl+Shift+V`나 우클릭을 씁니다. `Ctrl+V`는 앞에 `^[[200~`가 붙을 수 있습니다.
- 작업이 끝나면 push한 뒤 [github.com/codespaces](https://github.com/codespaces)에서 **Stop codespace**를 누릅니다.

## 역할 나누기

팀원을 A, B, C(, D, E)로 정합니다. A가 팀장입니다. 기록은 **실제로 한 사람이** 적습니다.

| 역할 | CONTRIBUTING에서 쓸 부분 | 트러블슈팅 실습 | 충돌 기록 |
|---|---|---|---|
| A | 브랜치 전략, 브랜치 이름 | amend (3명이면 reset도) | |
| B | 커밋 메시지 (3명이면 PR 규칙도) | stash | #1 |
| C | 코드 리뷰 (5명이 아니면 충돌 대응도) | revert | #2 |
| D (4명부터) | PR 규칙 | reset | #3을 추가 |
| E (5명) | 충돌 대응 | stash를 B와 함께, 역할을 나눠 기록 | #4를 추가 |

리뷰 담당은 이렇게 돌리면 모두 2개씩 하게 됩니다.

| | 3명 | 4명 | 5명 |
|---|---|---|---|
| 3단계 PR | A→B→C→A | A→B→C→D→A | A→B→C→D→E→A |
| 4단계 PR | A→C→B→A | A→D→C→B→A | A→E→D→C→B→A |

`A→B`는 "A가 B의 PR을 리뷰한다"는 뜻입니다.

## 1단계: 저장소 만들기 (팀장 A만)

1. GitHub에서 Organization을 만들고(무료), 그 안에 `git-team-project` 저장소를 만듭니다. **Public**으로 하고 README는 추가하지 않습니다. 무료 요금제에서는 비공개 저장소에 브랜치 보호를 적용할 수 없습니다.
2. 아래 명령으로 올립니다.

```powershell
cd "$HOME\Downloads\git-team-project"
git init -b main
git add .
git commit -m "chore: 저장소 기본 구조 추가"
git remote add origin https://github.com/codyssey-git-team-0224/git-team-project.git
git push -u origin main
```

3. 팀원을 저장소에 **Write** 권한으로 초대하고, 팀원은 메일이나 GitHub 알림에서 수락합니다. 권한이 없으면 승인해도 개수에 들어가지 않습니다.
4. 저장소 Settings → Branches에서 `main` 보호 규칙(classic branch protection rule)을 만듭니다.
   - Branch name pattern: `main`
   - Require a pull request before merging 켜기
   - Require approvals 켜고 1로 설정
   - Do not allow bypassing the above settings 켜기 (팀장도 규칙을 지키게 됩니다)
5. 설정 화면을 캡처해 둡니다. 5단계에서 씁니다.

## 2단계: 내 PC 준비 (A 외 모두)

```powershell
cd "$HOME\Downloads"
git clone https://github.com/codyssey-git-team-0224/git-team-project.git
cd git-team-project
```

모든 사람은 이름과 이메일, 메모장 편집기를 설정합니다. 이메일은 GitHub에 등록한 것이어야 내 커밋으로 표시됩니다.
공개 저장소라 커밋의 이메일도 공개됩니다. 숨기려면 GitHub Settings → Emails에 나오는 `noreply` 주소를 씁니다.

```powershell
git config --global user.name "내 이름"
git config --global user.email "GitHub에 등록한 이메일"
git config --global core.editor notepad
```

## 3단계: 함수 만들기와 충돌 (모두 동시에)

> **모두 PR을 만들고 리뷰와 승인까지 끝낼 때까지 아무도 병합하지 않습니다.** 먼저 병합한 뒤 브랜치를 만들면 충돌이 나지 않습니다.

1. GitHub의 Issues에서 이슈를 만듭니다. 예: `kim 유틸 함수 추가`. 이슈 번호를 기억합니다.
2. 브랜치를 만듭니다.

```powershell
git switch main
git pull
git switch -c feature/kim-utils
notepad src\kim_utils.py
```

3. `src\example_utils.py`를 참고해 함수를 하나 이상 만듭니다. 예: 평균 구하기, 글자 뒤집기, 원화 표시, 윤년 확인.
4. `notepad README.md`로 열어, 함수 목록의 `| 작성 필요 | 작성 필요 | 작성 필요 |` **그 줄을** 내 함수 설명으로 바꿉니다. 모두가 같은 줄을 바꾸기 때문에 나중에 충돌이 납니다.
5. 확인하고 올립니다.

```powershell
python -m doctest -v src/kim_utils.py
git add src/kim_utils.py README.md
git commit -m "feat: 평균 계산 함수 추가"
git push -u origin feature/kim-utils
```

6. GitHub에서 PR을 만듭니다. `Closes #` 뒤에 이슈 번호를 적고 What, Why, How를 채웁니다.
7. 담당한 PR을 리뷰합니다. PR의 **Files changed**에서 코드 줄 옆 `+`를 눌러 구체적으로 적습니다.
   - "빈 목록이 들어오면 0으로 나누게 되지 않나요?"
   - "`n`보다 `count`라고 쓰면 뜻이 더 잘 보일 것 같아요."
8. 리뷰를 받은 사람은 고쳐서 다시 push하고, 코멘트에 "빈 목록이면 0을 돌려주게 고쳤어요"처럼 답합니다.
9. 리뷰어가 수정한 것을 확인하고 **Review changes → Approve**로 승인합니다.
10. 모두 승인받았으면 **A부터 차례로** GitHub에서 Merge pull request(merge commit)를 누릅니다. A는 충돌 없이 병합됩니다.

### 충돌 해결 (B부터 한 명씩)

앞사람이 병합할 때마다 내 PR에 충돌 표시가 납니다. 내 브랜치에서 해결합니다.

```powershell
git switch feature/kim-utils
git fetch origin
git merge origin/main
```

`CONFLICT (content): Merge conflict in README.md`가 나오면 정상입니다. `notepad README.md`로 열면 이런 모양입니다.

```txt
<<<<<<< HEAD
| lee | `src/lee_utils.py` | 내가 쓴 줄 |
=======
| kim | `src/kim_utils.py` | main에 이미 있는 줄 |
>>>>>>> origin/main
```

**고치기 전에 이 부분과 터미널 출력을 따로 저장해 두세요.** 4단계 충돌 기록에 씁니다.
표시 세 줄(`<<<<<<<`, `=======`, `>>>>>>>`)을 지우고 두 사람의 줄을 모두 남긴 뒤 저장합니다.

```powershell
git add README.md
git commit --no-edit
git push
```

이제 PR을 병합합니다. 다음 사람은 이 병합이 끝난 뒤 같은 방법으로 시작합니다. 잘못했으면 commit하기 전에 `git merge --abort`로 처음 상태로 돌아갑니다.

## 4단계: 규칙 문서와 트러블슈팅 (모두)

이슈를 새로 만들고 브랜치를 만듭니다.

```powershell
git switch main
git pull
git switch -c feature/kim-docs
```

맡은 부분을 채웁니다. 남의 부분은 건드리지 않습니다. 규칙은 팀이 의논해서 정합니다.
실습할 때 나온 **내 터미널 출력**을 복사해 `docs\troubleshooting-log.md`에 붙입니다.

### amend: 방금 한 커밋 메시지 고치기 (push 전에)

```powershell
git add docs/CONTRIBUTING.md
git commit -m "docs: 브렌치 규칙"
git commit --amend -m "docs: 브랜치 이름 규칙 추가"
git log --oneline -2
```

커밋 번호가 바뀐 것을 확인합니다. 새 커밋으로 바꿔치기한 것이라서, 이미 push한 커밋에는 쓰지 않습니다.

### reset: 커밋만 취소하고 내용은 남기기 (push 전에)

문서를 고쳐 커밋한 다음 실행합니다.

```powershell
git reset --soft HEAD~1
git status
git commit -m "docs: PR 작성 규칙 추가"
```

`git status`에 파일이 초록색으로 남아 있으면 정상입니다.

### revert: 이미 push한 커밋 취소하기

```powershell
Set-Content src\mistake.txt "wrong"
git add src/mistake.txt
git commit -m "chore: 되돌리기 연습용 파일 추가"
git push -u origin feature/kim-docs
git revert --no-edit HEAD
git push
git log --oneline -3
```

실수한 커밋과 취소한 커밋이 둘 다 남습니다. 다른 사람이 받아 갔을 수 있는 기록을 지우지 않는 것이 핵심입니다.

### stash: 하던 일을 잠시 치워 두기

문서를 고치고 **커밋하지 않은 상태**에서 실행합니다.

```powershell
git stash
git switch main
git switch feature/kim-docs
git stash pop
git status
```

`stash` 뒤에는 고친 내용이 사라졌다가 `pop` 뒤에 돌아옵니다. 새로 만든 파일까지 넣으려면 `git stash -u`를 씁니다.

### 마무리

기록까지 적었으면 커밋하고 push한 뒤, 3단계처럼 PR → 리뷰 → 답글과 수정 → 승인 → 병합합니다.

```powershell
git add docs
git commit -m "docs: 트러블슈팅 실습 기록 추가"
git push -u origin feature/kim-docs
```

## 5단계: 제출 준비 (A)

이슈를 만들고, 4단계 PR이 모두 병합된 뒤 시작합니다.

```powershell
git switch main
git pull
git switch -c feature/kim-submission
git log --oneline --graph --all --output=docs/git-log.txt
notepad SUBMISSION.md
```

`SUBMISSION.md`에 팀원별 링크를 채웁니다. 브랜치 보호 화면은 `docs` 폴더에 이미지로 넣어 링크하고, 켠 설정을 글로도 적습니다.
평가가 글만 읽을 수 있기 때문입니다.

```powershell
git add SUBMISSION.md docs
git commit -m "docs: 제출물 링크와 Git 히스토리 추가"
git push -u origin feature/kim-submission
```

이 PR도 리뷰와 답글, 승인을 받아 병합합니다. 그다음 점검합니다. 아이디는 팀원 전원의 GitHub 아이디입니다.

```powershell
git switch main
git pull
python tools/check_submission.py codyssey-git-team-0224/git-team-project 아이디1 아이디2 아이디3
```

`[부족]`이 나온 항목을 고칩니다. 이 도구는 개수와 형식만 보므로 리뷰와 기록의 내용은 서로 읽어 봅니다.

## 보너스

- **히스토리 정리**: 4단계 브랜치를 **처음 push하기 전에** 합니다. 커밋이 3개 이상일 때 `git log --oneline`으로 전 상태를 저장하고 `git rebase -i HEAD~3`을 실행합니다. 메모장이 열리면 합칠 줄의 `pick`을 `squash`로, 메시지를 바꿀 줄은 `reword`로 고치고 저장한 뒤 닫습니다. 맨 위 줄은 `squash`로 바꿀 수 없습니다. 전후 결과를 `docs/history-cleanup.md`에 적습니다.
- **책임 리뷰어**: `.github/CODEOWNERS`에 실제 아이디를 넣고 `#`을 지웁니다. 지정한 사람은 Write 권한이 있어야 합니다.

## 스스로 설명해 보기

답을 보지 않고 팀원에게 말해 본 뒤 비교합니다.

| 질문 | 핵심 |
|---|---|
| 브랜치는 무엇인가요? | 커밋 하나를 가리키는 이름표입니다. 커밋하면 이름표가 새 커밋으로 옮겨 갑니다. 파일을 통째로 복사하는 것이 아닙니다. |
| 왜 나눠서 작업하나요? | 끝나지 않은 작업이 `main`을 깨뜨리지 않고, 여러 명이 동시에 일할 수 있습니다. |
| GitHub Flow는 무엇인가요? | `main`에서 짧은 브랜치를 만들고, PR과 리뷰를 거쳐 다시 `main`에 합치는 방식입니다. |
| PR과 리뷰는 왜 하나요? | 합치기 전에 실수를 찾고, 무엇을 왜 바꿨는지 기록하고, 코드를 아는 사람을 늘립니다. |
| 충돌은 왜 나나요? | 같은 부분을 서로 다르게 고쳐 Git이 고를 수 없기 때문입니다. `<<<<<<<`와 `=======` 사이가 지금 내 브랜치, `=======`와 `>>>>>>>` 사이가 합치려는 쪽입니다. |
| reset, revert, stash는 어떻게 다른가요? | reset은 이름표를 뒤로 옮깁니다(push 전). revert는 반대 내용의 새 커밋을 만듭니다(push 후). stash는 커밋하지 않은 작업을 잠시 치워 둡니다. |
