# 실무 협업의 핵심: 브랜치 전략 단계별 실습 교안 (대단원 3단계)

이 문서는 **대단원 1단계**([로컬 Git 기초 실습 교안](git-practice-guide.md))와 **대단원 2단계**([GitHub 원격·협업 실습 교안](github-practice-guide.md))를 마친 비전공자 및 취업 준비생이 팀 프로젝트의 <strong>브랜치 전략(GitHub Flow · Git Flow · Trunk-Based Development)</strong>과 실무 필수 도구(`stash`, `rebase`, `cherry-pick`)를 17단계로 익히는 실습 교안입니다.

> [!NOTE]
> **학습 대상 및 진행 방식**
> - 모든 실습은 GitHub 원격 연결 없이 <strong>내 컴퓨터의 독립된 실습 폴더(`branch-lab`)</strong>에서 안전하게 완주할 수 있습니다.
> - **1단계부터 17단계까지 순서대로** 따라 하며, 낯선 용어는 나오는 순간 쉬운 한국어로 바로 풀어 설명합니다.

## 시작 전 준비사항

- **선수 학습**: 대단원 1단계(`init`, `add`, `commit`, `log`) 및 대단원 2단계(`branch`, `switch`, `pull`, `push`, PR) 완료
- **Git 버전**: Git `2.23` 이상 설치 필요 (`git switch` 명령어를 사용하기 때문입니다.)
  - 확인 방법: 터미널에 `git --version` 입력
- **터미널 환경**: Windows `Git Bash`, macOS `터미널(Terminal)`, Linux 기본 터미널

---
## 파트 1. 브랜치 전략 이해 및 GitHub Flow 심화 (1~5단계)

### 1단계: 3대 브랜치 전략 한눈에 비교하기

여러 명이 함께 개발할 때 "브랜치를 어떻게 만들고 언제 합칠지" 정한 팀의 약속을 <strong>브랜치 전략(Branching Strategy)</strong>이라고 합니다.

| 전략 이름 | 핵심 브랜치 | 특징 및 장점 | 주의점 / 적합한 팀 |
|---|---|---|---|
| **GitHub Flow** | `main` + 짧은 `feature/*` | 단순하고 직관적, PR·코드 리뷰 중심, 빠른 배포 | 웹 서비스, 스타트업, **입문자 첫 추천** |
| **Git Flow** | `main` + `develop` + `feature/*` + `release/*` + `hotfix/*` | 출시·개발·긴급수정을 엄격히 분리 | 정기 배포·여러 버전을 동시에 관리하는 프로젝트 |
| **Trunk-Based Development** | `main`(Trunk) 중심, 수시간~하루 단위 통합 | 병합 충돌 최소화, 가장 빠른 통합 | 촘촘한 자동 테스트(CI/CD)와 Feature Flag가 갖춰진 숙련 팀 *(본 교안에서는 개념만 비교합니다)* |

- **확인 포인트**: "입문자·웹 프로젝트는 **GitHub Flow**부터 시작하고, 버전별 출시 관리가 필요할 때 **Git Flow**를 쓴다"는 기준을 이해했으면 다음 단계로 넘어갑니다.

---

### 2단계: 전용 실습 저장소(`branch-lab`) 만들기

대단원 1·2단계 폴더와 섞이지 않도록, 브랜치 전략 전용 로컬 저장소를 새로 만듭니다.

```bash
mkdir branch-lab
cd branch-lab
git init -b main

echo "v0.1 기본 골격" > app.txt
git add app.txt
git commit -m "초기화 : 기본 골격"
```

- **예상 출력**: `main` 브랜치에 첫 번째 커밋(`초기화 : 기본 골격`)이 생성됩니다.
- **확인 포인트**: `git log --oneline` 실행 시 커밋 1개가 보이면 성공입니다.

---

### 3단계: `GitHub Flow` 병합 ① — 갈래 흔적을 남기는 일반 병합 (`--no-ff`)

**`--no-ff` (No Fast-Forward)란?**: 두 브랜치가 충돌 없이 일직선으로 합쳐질 수 있더라도, **"이 기능 브랜치에서 작업했다가 합쳐졌다"는 병합 커밋 흔적을 일부러 남기는** 방식입니다.

```bash
# 기능 브랜치 생성·이동 후 커밋
git switch -c feature/header
echo "상단 메뉴" > header.txt
git add header.txt
git commit -m "추가 : 상단 메뉴"

# main으로 돌아와 --no-ff로 병합 후 브랜치 삭제
git switch main
git merge --no-ff feature/header -m "병합 : feature/header"
git branch -d feature/header
```

- **예상 출력**: `git log --oneline --graph`를 실행하면 `feature/header`가 잠깐 갈라졌다가 다시 합쳐진 가지 모양이 보입니다.
- **확인 포인트**: `header.txt`가 `main`에 반영되고 `feature/header` 브랜치가 삭제되었는지 확인합니다.

---

### 4단계: `GitHub Flow` 병합 ② — 커밋을 하나로 압축하는 스쿼시 병합 (`--squash`)

**`--squash` (스쿼시 병합)이란?**: 기능 브랜치에서 남긴 자잘한 중간 커밋 여러 개(`작업중 1`, `작업중 2` 등)를 **단 하나의 깔끔한 커밋으로 압축**해 `main`에 반영하는 방식입니다.

> [!IMPORTANT]
> **스쿼시 병합 시 꼭 알아야 할 2가지**
> 1. `git merge --squash`는 변경 내용만 장바구니에 모아 둘 뿐 **자동으로 커밋하지 않으므로** 반드시 `git commit`을 직접 실행해야 합니다.
> 2. 이력 연결선이 남지 않기 때문에 이후 `git branch -d`를 실행하면 `not fully merged` 오류가 납니다. 스쿼시 커밋을 완료한 뒤에는 <strong>강제 삭제(`-D`)</strong>로 정리해야 합니다.

```bash
# 중간 커밋 2개 생성
git switch -c feature/footer
echo "하단 정보 1" > footer.txt
git add footer.txt
git commit -m "작업중 : 하단 1"
echo "하단 정보 완성" > footer.txt
git add footer.txt
git commit -m "작업중 : 하단 2"

# main에서 --squash 병합 후 수동 커밋 및 -D로 정리
git switch main
git merge --squash feature/footer
git commit -m "기능 : 하단 정보 완성 (스쿼시)"
git branch -D feature/footer
```

- **예상 출력**: `main`에는 중간 커밋 2개 대신 `기능 : 하단 정보 완성 (스쿼시)` 커밋 1개만 남습니다.
- **확인 포인트**: `git log --oneline`에 깔끔한 커밋 1개만 추가되었는지 확인합니다.

---

### 5단계: 병합 전략 선택 기준 정리 및 그래프 확인

지금까지 만든 이력 그래프를 한눈에 확인하고 두 병합 방식의 차이를 정리합니다.

```bash
git log --oneline --graph --all
```

- **언제 무엇을 쓰나요?**:
  - 기능 단위의 브랜치 갈래를 그대로 보존해 추적하고 싶다면 **`--no-ff`**
  - 중간 시행착오 커밋을 숨기고 `main` 이력을 1기능 = 1커밋으로 깔끔하게 유지하고 싶다면 **`--squash`**
- **확인 포인트**: 그래프에서 `--no-ff`의 갈래 흔적과 `--squash`의 일직선 커밋 차이를 구분할 수 있으면 파트 1 완료입니다.

---

## 파트 2. 체계적인 버전 출시 — Git Flow 실전 사이클 (6~10단계)

### 6단계: `Git Flow` 기본 뼈대 만들기 (`main` + `develop`)

**Git Flow**는 실제 서비스 중인 <strong>출시용 브랜치(`main`)</strong>와 다음 버전을 계속 개발하는 <strong>개발용 브랜치(`develop`)</strong> 두 개를 항상 유지하는 전략입니다.

```bash
# main에서 develop 브랜치 생성 및 이동
git switch -c develop
git branch
```

- **예상 출력**: `main`과 `* develop` 두 개의 장기 브랜치가 목록에 보입니다.
- **확인 포인트**: 현재 위치가 `develop`인지 확인합니다.

---

### 7단계: `feature/*` 브랜치에서 기능 개발 후 `develop`에 합치기

새 기능을 만들 때는 `main`이 아니라 <strong>`develop`</strong>에서 `feature/<기능명>` 브랜치를 따서 작업하고, 완료되면 다시 `develop`으로 합칩니다.

```bash
git switch -c feature/login develop
echo "로그인 기능" > login.txt
git add login.txt
git commit -m "기능 : 로그인"

git switch develop
git merge --no-ff feature/login -m "병합 : feature/login"
git branch -d feature/login
```

- **예상 출력**: `login.txt`가 `develop`에 추가되며, 아직 `main`에는 반영되지 않았습니다.
- **확인 포인트**: `develop`에만 `login.txt`가 있고 `main`은 안정 상태를 유지하는지 확인합니다.

---

### 8단계: `release/*` 브랜치로 출시 준비하기

이번 출시에 포함할 기능들이 `develop`에 모이면, 출시 마무리(버전 번호 기록, 오타 수정)만 전담하는 **`release/v1.0.0`** 브랜치를 만듭니다. (이 동안 다른 팀원은 `develop`에서 다음 버전 기능을 계속 개발할 수 있습니다.)

```bash
git switch -c release/v1.0.0 develop
echo "1.0.0" > VERSION
git add VERSION
git commit -m "출시 준비 : v1.0.0"
```

- **예상 출력**: `release/v1.0.0` 브랜치에 `VERSION` 파일이 생성됩니다.
- **확인 포인트**: `cat VERSION` 실행 시 `1.0.0`이 출력되면 성공입니다.

---

### 9단계: `release/*`를 `main`과 `develop`에 합치고 공식 버전 태그(`git tag -a`) 남기기

출시 준비가 끝나면 `release/v1.0.0`을 <strong>`main`(실제 배포)</strong>과 **`develop`(개발 동기화)** 양쪽에 모두 합치고, 출시 시점에 공식 책갈피(**태그**)를 꽂습니다.

- **애노테이티드 태그(`git tag -a`)란?**: 단순 이름만 붙이는 가벼운 태그와 달리, 만든 사람·날짜·출시 설명까지 함께 영구 기록하는 **공식 릴리스용 태그**입니다.
- **원격 푸시 주의**: 일반 `git push`만으로는 태그가 GitHub에 올라가지 않으므로, 팀 저장소에서는 `git push origin v1.0.0`(또는 `git push origin --tags`)를 별도로 실행해야 합니다.

```bash
# 1) main에 병합하고 v1.0.0 공식 태그 생성
git switch main
git merge --no-ff release/v1.0.0 -m "출시 : v1.0.0"
git tag -a v1.0.0 -m "공식 1.0.0 출시"

# 2) develop에도 출시 준비 변경사항 동기화 후 release 브랜치 삭제
git switch develop
git merge --no-ff release/v1.0.0 -m "동기화 : release/v1.0.0"
git branch -d release/v1.0.0

git tag
```

- **예상 출력**: `git tag` 결과에 `v1.0.0`이 출력됩니다.
- **확인 포인트**: `main`과 `develop` 모두 `VERSION`(`1.0.0`)을 가지고 있고 `v1.0.0` 태그가 생성되었으면 성공입니다.

---

### 10단계: 긴급 장애 수정 (`hotfix/*`) 처리하기

배포된 서비스(`main`)에 치명적인 버그가 발생하면 `develop`의 미완성 기능과 섞이지 않도록 **`main`에서 직접 `hotfix/*` 브랜치**를 만들어 고친 뒤, **`main`과 `develop` 양쪽에 모두 반영**합니다.

```bash
# 1) main에서 hotfix/v1.0.1 생성 후 긴급 수정
git switch -c hotfix/v1.0.1 main
echo "1.0.1" > VERSION
git add VERSION
git commit -m "긴급수정 : v1.0.1"

# 2) main에 반영하고 v1.0.1 태그 생성
git switch main
git merge --no-ff hotfix/v1.0.1 -m "긴급배포 : v1.0.1"
git tag -a v1.0.1 -m "긴급 패치 1.0.1"

# 3) develop에도 버그 수정 내역 동기화 후 hotfix 삭제
git switch develop
git merge --no-ff hotfix/v1.0.1 -m "동기화 : hotfix/v1.0.1"
git branch -d hotfix/v1.0.1
```

- **예상 출력**: `git tag`에 `v1.0.0`과 `v1.0.1`이 나란히 표시되고, `main`·`develop` 모두 `1.0.1` 버전을 갖습니다.
- **확인 포인트**: 왜 `hotfix`를 `main`과 `develop` 양쪽에 합쳐야 하는지(다음 버전에서 같은 버그가 재발하지 않도록) 이해했으면 파트 2 완료입니다.

---
## 파트 3. 실무 필수 도구: `stash`, `rebase`, `cherry-pick` (11~17단계)

### 11단계: 작업 중 급한 브랜치 전환이 필요할 때 (`git stash -u`)

아직 커밋하기 애매한 미완성 작업을 하다가 급하게 다른 브랜치로 이동해야 할 때, 작업 내용을 임시 서랍에 치워 두고 폴더를 깨끗하게 비웁니다.

- **미추적 파일(`-u`) 주의**: 기본 `git stash`는 Git이 이미 추적 중인 파일만 보관하고 **새로 만든 파일(`Untracked`)은 그대로 남겨 둡니다**. 새 파일까지 함께 치우려면 반드시 **`-u`** 옵션을 붙이세요.

```bash
# 기존 파일 수정 + 새 파일 생성
echo "작업 중 수정" >> app.txt
echo "새로 만든 미추적 파일" > draft.txt

# 새 파일까지 포함해 임시 서랍에 보관
git stash -u -m "임시보관 : 작업중 파일"
git status
```

- **예상 출력**: `Saved working directory...` 메시지와 함께 `git status`가 `working tree clean` 상태가 됩니다.
- **확인 포인트**: `draft.txt`까지 서랍에 들어가 폴더가 깨끗해졌는지 확인합니다.

---

### 12단계: 보관한 작업 목록 확인하고 다시 꺼내기 (`list`, `pop`, `apply`)

급한 일을 마치고 돌아왔다면 임시 서랍에서 아까 치워 둔 작업을 다시 꺼냅니다.

- **`pop` vs. `apply`**: <strong>`git stash pop`</strong>은 작업을 꺼내 적용한 뒤 서랍에서 삭제하고, <strong>`git stash apply`</strong>는 적용한 뒤에도 서랍에 복사본을 남겨 둡니다.

```bash
# 보관 목록 확인
git stash list

# 가장 최근 보관 작업 꺼내 적용하고 서랍 비우기
git stash pop
git status
```

- **예상 출력**: `app.txt` 수정 내역과 `draft.txt`가 원래대로 복구됩니다. (실습을 이어가기 위해 `git add .` 후 `git commit -m "저장 : 임시보관 작업 완료"`로 정리해 두세요.)
- **확인 포인트**: `git stash list`가 비어 있고 파일이 복구되었는지 확인합니다.

---

### 13단계: `git rebase` 개념과 절대 황금률(Golden Rule) 이해하기

**`git rebase`란?**: 내 기능 브랜치의 출발점(Base)을 최신 `main`의 끝부분으로 통째로 옮겨서, 병합 커밋 없이 **일직선의 깔끔한 이력**을 만드는 도구입니다.

> [!CAUTION]
> **Rebase의 절대 황금률 (Golden Rule of Rebasing)**
> **이미 GitHub 원격 저장소에 `push`해서 팀원과 공유한 커밋은 절대 `rebase`하지 마세요.**
> `rebase`는 커밋 해시(고유 번호)를 새로 만들기 때문에, 팀원의 기록과 충돌해 저장소가 크게 꼬입니다. `rebase`는 오직 **아직 내 컴퓨터에만 있는 로컬 전용 브랜치**에서만 사용하세요. *(참고: 만약 개인 작업 브랜치를 정리한 뒤 불가피하게 원격에 다시 올려야 할 때는 팀원 커밋을 덮어쓰지 않도록 보호하는 `git push --force-with-lease` 옵션을 사용합니다.)*

- **확인 포인트**: "공유된 커밋은 절대 `rebase`하지 않는다"는 황금률을 이해했으면 다음 단계로 넘어갑니다.

---

### 14단계: 내 컴퓨터 전용 기능 브랜치를 최신 `main` 위로 옮기기 (`git rebase main`)

내 컴퓨터에만 있는 `feature/search` 브랜치를 최신 `main` 커밋 뒤로 깔끔하게 이어 붙입니다.

```bash
# 1) 로컬 전용 기능 브랜치에서 커밋 1개 생성
git switch -c feature/search
echo "검색 기능" > search.txt
git add search.txt
git commit -m "기능 : 검색"

# 2) 그동안 main에 새 커밋이 1개 추가된 상황 만들기
git switch main
echo "공지 업데이트" > docs.txt
git add docs.txt
git commit -m "문서 : 공지 업데이트"

# 3) feature/search로 돌아와 최신 main 위로 rebase
git switch feature/search
git rebase main
```

- **예상 출력**: `Successfully rebased and updated refs/heads/feature/search.` 메시지가 나타납니다.
- **확인 포인트**: `git log --oneline -n 3` 실행 시 `기능 : 검색` 바로 아래에 `문서 : 공지 업데이트`가 나란히 보이면 성공입니다.

---

### 15단계: `merge`와 `rebase`의 이력 그래프 차이 확인하기

방금 `rebase`한 `feature/search`와 기존 `main`의 그래프를 함께 그려 보고 차이를 눈으로 확인합니다.

```bash
git log --oneline --graph --all -n 8
```

- **예상 출력**: `feature/search`가 갈라진 가지(`*` 두 줄)가 아니라 `main` 위로 <strong>한 줄(`*`)</strong>로 매끈하게 이어져 보입니다.
- **확인 포인트**: `merge`는 합류 지점에 병합 커밋이 생기고, `rebase`는 일직선 이력이 된다는 차이를 이해했으면 성공입니다.

---

### 16단계: 다른 브랜치의 특정 커밋 하나만 콕 집어 가져오기 (`git cherry-pick`)

브랜치 전체를 합치지 않고, 다른 브랜치에 있는 **딱 하나의 버그 수정 커밋**만 현재 브랜치로 복사해 옵니다.

```bash
# 1) main으로 돌아가서 다른 브랜치(feature/extra)에 커밋 1개 만들기
git switch main
git switch -c feature/extra
echo "버그 패치" > extra_bugfix.txt
git add extra_bugfix.txt
git commit -m "수정 : 특정 버그 패치"

# 방금 만든 커밋의 해시 확인 (맨 위 7자리)
git log --oneline -n 1

# 2) main으로 돌아와 해당 커밋 해시만 cherry-pick으로 가져오기
git switch main
git cherry-pick <방금_확인한_커밋해시>
```

- **예상 출력**: `extra_bugfix.txt`가 `main`에 새 커밋으로 적용됩니다.
- **확인 포인트**: `ls` 실행 시 `extra_bugfix.txt`가 `main`에 들어와 있으면 성공입니다.

---

### 17단계: 대단원 1~3단계 전체 로드맵 정리 및 팀 규칙 선택하기

축하합니다! 대단원 1단계(로컬 Git) → 대단원 2단계(GitHub·PR) → 대단원 3단계(브랜치 전략)까지 버전 관리의 전체 여정을 완주했습니다.

- **프로젝트 시작 시 브랜치 규칙 추천**:
  - **개인/소규모 팀·웹 서비스**: `GitHub Flow` + `--squash`(또는 `--no-ff`) + `git stash -u`
  - **정기 출시·버전 관리 앱**: `Git Flow`(`main`/`develop`/`release/*`/`hotfix/*`) + `git tag -a`
- **확인 포인트**: 내 다음 프로젝트에 어떤 브랜치 전략을 적용할지 한 가지를 정했다면 모든 실습 단계를 완료했습니다!

---
## 패닉 탈출 & 트러블슈팅 가이드

고급 브랜치 도구(`rebase`, `stash`, `cherry-pick`) 사용 중 발생할 수 있는 4가지 대표 위기 상황과 안전한 탈출 방법입니다.

### 상황 1. `git rebase` 도중 충돌이 나서 터미널이 `(main|REBASE 1/2)` 상태에 멈췄어요!

- **원인**: `rebase`로 커밋을 하나씩 다시 쌓는 과정에서 같은 줄이 겹쳤습니다.
- **즉각 해결 방법 (2가지 중 선택)**:
  - **안전하게 전부 취소하고 `rebase` 전으로 되돌리기**:

```bash
git rebase --abort
```

  - **충돌을 고치고 계속 진행하기**: 충돌 마커(`<<<<<<<`, `=======`, `>>>>>>>`)를 지운 뒤 아래 명령을 실행합니다.

```bash
git add <충돌난_파일명>
git rebase --continue
```

### 상황 2. `rebase`를 잘못 실행해서 커밋들이 이상해지거나 사라진 것 같아요!

- **원인**: `rebase` 도중 실수했거나 이미 `rebase`를 끝냈는데 결과가 마음에 들지 않는 경우입니다.
- **즉각 복구 방법 (`git reflog`)**: `rebase` 전의 원래 커밋 해시는 `reflog` 블랙박스에 그대로 남아 있습니다.

```bash
# 1) rebase 실행 직전의 해시(예: a1b2c3d) 찾기
git reflog

# 2) rebase 직전 시점으로 되돌리기
git reset --hard <rebase_직전_해시>
```

### 상황 3. `git stash pop`을 했는데 충돌이 나면서 서랍(`stash`)이 안 비워져요!

- **원인**: `stash pop` 중 충돌이 발생하면 Git은 데이터 유실을 막기 위해 **서랍을 자동으로 지우지 않고 남겨 둡니다**.
- **해결 방법**:
  1. 충돌 마커를 지워 파일을 정리한 뒤 `git add <파일명>`을 실행합니다.
  2. 남아 있는 서랍 목록을 수동으로 비웁니다.

```bash
git stash drop
```

### 상황 4. `git cherry-pick` 도중 충돌이 나서 멈췄어요!

- **원인**: 가져오려는 커밋의 변경 줄과 현재 브랜치의 내용이 겹쳤습니다.
- **해결 방법**: 취소하려면 `git cherry-pick --abort`, 충돌을 고치고 이어가려면 `git add <파일명>` 후 `git cherry-pick --continue`를 실행합니다.
