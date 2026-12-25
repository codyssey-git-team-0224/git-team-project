# Git 협업 연습 저장소

3~5명이 GitHub Flow로 함께 작업하면서 이슈, PR, 코드 리뷰, 충돌 해결을 연습하는 저장소입니다.
결과물은 **(A) 유틸 함수 모음**을 골랐습니다. 팀원마다 파이썬 함수를 하나 이상 만듭니다.

## 함수 목록

| 만든 사람 | 파일 | 하는 일 |
|---|---|---|
| lee | `src/lee_utils.py` | 윤년인지 확인 |

## 실행 방법

Python 3.10 이상이 필요합니다. 함수 설명에 적힌 예시가 실제로 맞는지 확인합니다.

```powershell
python -m doctest -v src/example_utils.py
```

마지막에 `Test passed.`가 나오면 정상입니다. 다른 팀원의 파일은 파일 이름만 바꿔 실행합니다.

## 폴더 구조

| 위치 | 내용 |
|---|---|
| `src/` | 팀원별 유틸 함수 |
| `docs/CONTRIBUTING.md` | 협업 규칙, GitHub Flow를 고른 이유 |
| `docs/conflict-resolution.md` | 충돌 해결 기록 |
| `docs/troubleshooting-log.md` | amend, reset, revert, stash 실습 기록 |
| `docs/TEAM_GUIDE.md` | 미션 진행 순서 |
| `SUBMISSION.md` | 팀원별 이슈와 PR 링크 모음 |
| `tools/check_submission.py` | 제출 전 점검 도구 |
