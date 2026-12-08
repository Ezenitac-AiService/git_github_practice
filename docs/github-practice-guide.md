# 왕초보를 위한 GitHub 원격 저장소 및 협업 단계별 실습 교안 (대단원 2단계)

이 문서는 **대단원 1단계**([로컬 Git 기초 실습 교안](git-practice-guide.md))를 마친 비전공자 및 취업 준비생이 내 컴퓨터의 Git 저장소를 <strong>GitHub(원격 코드 보관·협업 서비스)</strong>와 연결하고, 안전하게 브랜치를 나누어 협업하는 과정을 17단계로 따라 하며 익히는 실습 교안입니다.

> [!NOTE]
> **학습 대상 및 진행 방식**
> - 사전 컴퓨터 이론 지식이 없어도 이해할 수 있도록 낯선 용어는 나오는 순간 쉬운 말로 바로 풀어 설명합니다.
> - **1단계부터 17단계까지 순서대로** 따라 해야 앞 단계의 연결 상태가 다음 단계로 자연스럽게 이어집니다.
> - 예시 주소의 `<내_GitHub_아이디>`, `<저장소_이름>`, `<브랜치_이름>` 부분은 반드시 **본인의 실제 계정·저장소·브랜치 이름**으로 바꾸어 입력하세요.

## 시작 전 준비사항

- **선수 학습**: 대단원 1단계(`git init`, `add`, `commit`, `status`, `log`, `restore`) 완료
- **Git 버전**: Git `2.23` 이상 설치 필요 (`git switch` 명령어를 사용하기 때문입니다.)
  - 확인 방법: 터미널에 `git --version` 입력
- **GitHub 계정**: [GitHub](https://github.com/) 회원가입 및 로그인 완료
- **터미널(명령 프롬프트) 환경**:
  - **Windows**: `Git Bash` 실행
  - **macOS**: `터미널(Terminal)` 앱 실행
  - **Linux**: 기본 터미널 실행
- **범위 안내**: 이 교안은 GitHub 원격 연결과 **단일 작업 브랜치 + Pull Request(PR) 기본 협업**까지 다룹니다. `Git Flow`·`rebase`·`stash` 등 본격적인 **브랜치 전략**은 다음 **대단원 3단계**에서 다룹니다.

---
## 파트 1. GitHub 인증 및 원격 저장소 연결·복제 (1~6단계)

### 1단계: GitHub HTTPS 인증 방식 이해 및 준비하기

GitHub는 2021년부터 일반 계정 비밀번호로 `git push`하는 방식을 폐지했습니다. 첫 `push` 전에 컴퓨터가 GitHub 본인 인증을 어떻게 처리하는지 확인합니다.

- **Git Credential Manager(GCM)란?**: 첫 `git push`나 `git clone` 시 브라우저 로그인 창을 자동으로 띄워 OAuth 인증을 끝낸 뒤, 운영체제 금고에 안전하게 저장해 주는 공식 도구입니다. (Windows `Git for Windows`에는 기본 포함되어 있습니다.)
- **Personal Access Token(PAT)이란?**: 브라우저 팝업 대신 비밀번호 입력 창이 떴을 때, 계정 비밀번호 대신 붙여넣는 전용 보안 열쇠(GitHub `Settings` → `Developer settings` → `Personal access tokens`에서 발급)입니다.

> [!WARNING]
> **보안 주의**: `https://<토큰>@github.com/...`처럼 **원격 주소 안에 토큰을 직접 넣지 마세요**. `.git/config` 파일에 토큰이 일반 글자로 저장되어 유출 위험이 커집니다.

- **확인 포인트**: 브라우저 팝업(GCM)으로 로그인하거나, 비밀번호 입력 창이 뜨면 PAT를 붙여넣는다는 점을 이해했으면 다음 단계로 넘어갑니다.

---

### 2단계: GitHub 웹에서 빈 원격 저장소 만들기

내 컴퓨터의 코드를 올려 둘 온라인 보관함(원격 저장소)을 GitHub 웹사이트에 새로 만듭니다.

1. GitHub 로그인 후 오른쪽 위 **`+`** 버튼 → <strong>`New repository`</strong>를 클릭합니다.
2. <strong>`Repository name`</strong>에 저장소 이름(예: `git-practice`)을 입력합니다.
3. 공개 범위(`Public` 또는 `Private`)를 선택합니다.

> [!CAUTION]
> **빈 저장소 유지 주의**: 아래쪽에 있는 <strong>`Add a README file`</strong>과 **`.gitignore`** 체크박스는 **절대 체크하지 마세요**. 이미 파일이 있는 저장소를 만들면 다음 단계에서 첫 `git push`가 거절(`unrelated histories`)됩니다.

4. 맨 아래 **`Create repository`** 버튼을 클릭합니다.
5. 생성된 화면에 표시된 `https://github.com/<내_GitHub_아이디>/<저장소_이름>.git` 주소를 복사해 둡니다.

- **확인 포인트**: "Quick setup" 안내 화면과 `.git`으로 끝나는 HTTPS 주소가 보이면 성공입니다.

---

### 3단계: 기존 로컬 저장소를 GitHub에 연결하고 첫 `push` 하기

대단원 1단계에서 만들었던 `git-practice` 폴더처럼 **이미 커밋이 있는 내 컴퓨터 저장소**를 방금 만든 GitHub 빈 저장소와 연결합니다.

- **원격 저장소(`remote`)와 `origin`이란?**: 인터넷 상의 GitHub 저장소를 가리키는 별명입니다. 첫 번째 원격 저장소는 관습적으로 **`origin`**(원본)이라고 부릅니다.
- **`push`란?**: 내 컴퓨터(로컬)에 쌓아 둔 커밋 기록을 GitHub(원격)로 밀어 올리는 작업입니다.

```bash
# 기존 로컬 저장소 폴더로 이동 (예: git-practice)
cd git-practice

# 1) GitHub 저장소 주소를 'origin'이라는 이름으로 연결
git remote add origin https://github.com/<내_GitHub_아이디>/<저장소_이름>.git

# 2) 기본 브랜치 이름을 'main'으로 통일
git branch -M main

# 3) 로컬 main 브랜치의 커밋을 origin으로 업로드 (-u로 기본 연결 기억)
git push -u origin main
```

- **예상 출력**: 인증 완료 후 `branch 'main' set up to track 'origin/main'` 메시지가 나오고, GitHub 웹페이지를 새로고침하면 `01.txt` 등 파일이 보입니다.
- **확인 포인트**: GitHub 저장소 웹 화면에서 내 파일 목록이 보이면 성공입니다.

---

### 4단계: 새 폴더(`ex02`)에서 시작해 GitHub 새 저장소에 연결하기

이번에는 반대로 **완전히 빈 폴더**에서 시작해 파일 생성 → Git 초기화 → 첫 커밋 → GitHub 새 저장소 연결까지 한 흐름으로 연습합니다. (먼저 GitHub 웹에서 `ex02`라는 빈 저장소를 2단계와 같이 새로 만들어 두세요.)

```bash
# 기존 git-practice 폴더 바깥(상위 폴더)으로 먼저 이동
cd ..

# 새 폴더 생성 및 이동
mkdir ex02
cd ex02

# 첫 파일 생성, 초기화, 커밋, main 지정, 원격 연결 및 push
echo "# ex02" >> README.md
git init
git add README.md
git commit -m "first commit"
git branch -M main
git remote add origin https://github.com/<내_GitHub_아이디>/ex02.git
git push -u origin main
```

- **예상 출력**: GitHub `ex02` 저장소를 새로고침하면 화면 아래쪽에 `# ex02` 제목이 적힌 `README.md`가 바로 렌더링되어 보입니다.
- **확인 포인트**: 새 폴더에서 만든 `README.md`가 GitHub 화면에 정상 표시되는지 확인합니다.

---

### 5단계: 기존 GitHub 저장소를 내 컴퓨터로 복제하기 (`git clone`)

이미 GitHub에 올라와 있는 저장소를 통째로 내 컴퓨터에 내려받습니다.

- **`git clone`이란?**: 원격 저장소의 모든 파일과 전체 커밋 이력, 그리고 `origin` 연결 설정까지 한 번에 복사해 새 폴더를 만들어 주는 명령어입니다.

> [!WARNING]
> **폴더 중첩 주의**: `git clone`을 실행하기 전에 반드시 `cd ..` 등으로 **기존 `.git`이 있는 폴더 바깥**으로 나와야 합니다. 저장소 안에서 또 `clone`하면 폴더가 중첩되어 관리가 꼬입니다.

1. 웹 브라우저에서 복제할 GitHub 저장소 페이지로 이동합니다.
2. 초록색 **`<> Code`** 버튼을 클릭하고 **`HTTPS`** 탭에서 복사 아이콘을 눌러 주소를 복사합니다.
3. 상위 폴더로 이동한 뒤 `git clone`을 실행합니다.

```bash
# 기존 저장소 폴더 바깥으로 이동
cd ..

# 새 이름으로 복제해 기존 ex02 폴더와 구분 (실습용 이름: ex02-clone)
git clone https://github.com/<내_GitHub_아이디>/ex02.git ex02-clone
cd ex02-clone
```

- **예상 출력**: `Cloning into 'ex02-clone'...` 메시지 후 `ex02-clone` 폴더 안에 `README.md`가 내려받아집니다.
- **확인 포인트**: `ls -a` 실행 시 `.git`과 `README.md`가 함께 보이면 성공입니다.

---

### 6단계: 연결된 원격 저장소 확인 및 주소 변경하기 (`git remote`)

현재 폴더가 어떤 GitHub 주소와 연결되어 있는지 확인하고, 필요할 때 연결을 끊거나 다른 주소로 다시 연결합니다.

```bash
# 연결된 원격 저장소 이름과 주소 확인
git remote -v

# 'origin' 연결 해제하기
git remote remove origin

# 다시 올바른 GitHub 저장소 주소로 연결하기
git remote add origin https://github.com/<내_GitHub_아이디>/ex02.git
```

- **참고**: `origin` 대신 다른 이름을 쓸 수도 있지만, 이름을 바꾸면 `git push -u <변경한이름> main`, `git pull <변경한이름> main`처럼 매번 새 이름을 적어야 하므로 보통 `origin`을 그대로 유지합니다. (단, 전혀 다른 프로젝트 저장소를 연결하면 이력이 충돌하므로 반드시 같은 프로젝트 주소를 연결하세요.)
- **확인 포인트**: `git remote -v`를 다시 실행했을 때 `origin`의 `fetch`·`push` 주소가 정확히 나오면 파트 1 완료입니다.

---

## 파트 2. 일상 동기화 루틴: `pull` → 작업 → `push` (7~9단계)

### 7단계: 작업 시작 전 원격 저장소 최신 내용 받아오기 (`git pull`)

여러 컴퓨터(집/학원)에서 작업하거나 팀원과 함께 쓸 때는 **작업을 시작하기 전에 반드시** GitHub의 최신 내용을 먼저 내 컴퓨터로 가져와야 합니다.

- **`git pull`이란?**: 원격 저장소(`origin`)에 새로 올라온 커밋을 내 컴퓨터의 현재 브랜치(`main`)로 내려받아 합치는 명령어입니다.

```bash
git pull origin main
```

- **예상 출력**: 이미 최신이면 `Already up to date.`가 나오고, 새 변경이 있으면 내려받은 파일 목록이 표시됩니다.
- **확인 포인트**: 작업 전 `git pull origin main`을 먼저 실행하는 습관을 기억합니다.

---

### 8단계: 파일 수정 후 `add` → `commit` → `push` 실행하기

최신 상태로 맞춘 뒤 파일을 수정하고, 커밋을 남겨 GitHub로 전송합니다.

```bash
echo "원격 동기화 테스트" >> README.md
git add README.md
git commit -m "수정 : README.md"
git push -u origin main
```

- **예상 출력**: 업로드 진행률(`100%`)이 표시되고, GitHub 웹페이지를 새로고침하면 `원격 동기화 테스트` 줄이 추가되어 보입니다.
- **확인 포인트**: 로컬 수정 내용이 GitHub 웹 화면에도 반영되었는지 확인합니다.

---

### 9단계: `pull` 없이 `push`할 때 발생하는 거절(`rejected`) 이해하기

만약 GitHub(원격)에 내가 아직 내려받지 않은 새 커밋이 있는데, `git pull`을 건너뛰고 바로 `git push`를 시도하면 Git이 안전을 위해 업로드를 막습니다.

```text
! [rejected]        main -> main (fetch first)
error: failed to push some refs to '...'
hint: Updates were rejected because the remote contains work that you do not have locally.
```

- **왜 막을까요?**: 내 작업으로 다른 사람(또는 다른 컴퓨터에서 올린) 최신 작업을 덮어써 지워 버리지 않도록 보호하기 위함입니다.
- **해결 순서**: 당황하지 말고 <strong>`git pull origin main`</strong>으로 원격 내용을 먼저 받아온 뒤(충돌이 나면 해결 후 커밋), 다시 <strong>`git push -u origin main`</strong>을 실행하면 됩니다.
- **확인 포인트**: `push`가 거절되면 "먼저 `pull`로 최신 내용을 받아야 한다"는 원칙을 이해했으면 파트 2 완료입니다.

---
## 파트 3. 협업자 · 브랜치 · Pull Request 실전 워크플로우 (10~17단계)

### 10단계: GitHub 저장소 협업자 초대 및 수락하기

팀원과 하나의 GitHub 저장소를 함께 사용하려면 저장소 주인이 팀원에게 `push` 권한을 열어 주어야 합니다.

- **짝과 함께 실습할 때 (2인 협업)**:
  1. 저장소 주인이 GitHub 저장소 페이지의 <strong>`Settings`</strong> → 왼쪽 메뉴 <strong>`Collaborators`</strong> → <strong>`Manage access`</strong> → <strong>`Add people`</strong>을 클릭합니다.
  2. 팀원의 GitHub 아이디나 이메일을 검색해 초대를 보냅니다.
  3. 초대받은 팀원은 GitHub 알림(또는 이메일)에서 <strong>`Accept invitation`</strong>을 눌러 수락한 뒤, 5단계처럼 `git clone`으로 저장소를 내려받습니다.
- **혼자 실습할 때 (1인 자습)**: 자기 자신은 협업자로 초대할 수 없으므로 초대 절차는 건너뛰고, 내 저장소에서 바로 11단계부터 끝까지(브랜치 생성·PR·셀프 리뷰·병합) 동일하게 진행하면 됩니다.
- **확인 포인트**: 팀원의 수락이 끝났거나(2인), 본인 저장소에서 진행할 준비가 되었으면(1인) 다음 단계로 넘어갑니다.

---

### 11단계: `main` 브랜치 보호 및 새 작업 브랜치 만들기

`git clone`으로 내려받은 기본 브랜치 <strong>`main`</strong>은 언제든 배포할 수 있는 깨끗한 기준선으로 유지해야 합니다. 새 작업을 시작할 때는 `main`을 직접 고치지 않고 <strong>작업 전용 가지(브랜치)</strong>를 먼저 만듭니다.

- **브랜치(`branch`)란?**: 원본(`main`)을 건드리지 않고 안전하게 기능을 실험하거나 수정할 수 있는 독립 작업 공간입니다.

```bash
# 새 작업 브랜치 만들기 (예: feature/intro)
git branch feature/intro

# 전체 브랜치 목록과 현재 위치(*) 확인
git branch
```

- **예상 출력**: `feature/intro`와 `* main`이 보입니다. 아직 `*` 별표가 `main`에 붙어 있으므로 현재 위치는 여전히 `main`입니다.
- **확인 포인트**: `git branch` 목록에 새 브랜치 이름이 보이면 성공입니다.

---

### 12단계: 작업 브랜치로 이동하기 (`git switch`)

방금 만든 작업 브랜치로 현재 작업 위치를 옮깁니다.

- **유용한 단축 팁**: `git branch`와 `git switch`를 따로 치는 대신 `git switch -c <브랜치_이름>`을 실행하면 브랜치 생성과 이동을 한 번에 처리할 수 있습니다.

```bash
git switch feature/intro
git branch
```

- **예상 출력**: `Switched to branch 'feature/intro'` 메시지가 나오고, `git branch`를 치면 `*` 별표가 `feature/intro` 앞에 붙어 있습니다.
- **확인 포인트**: `*` 별표가 `main`이 아닌 `feature/intro`에 있는지 반드시 확인한 뒤 파일을 수정합니다.

---

### 13단계: 작업 브랜치에서 파일 수정·커밋 후 GitHub에 올리기

작업 브랜치에서 새 파일을 만들고 커밋한 뒤, 그 브랜치를 GitHub 원격 저장소(`origin`)로 올립니다.

```bash
echo "자기소개 페이지 초안" > intro.txt
git add intro.txt
git commit -m "추가 : intro.txt"
git push -u origin feature/intro
```

- **예상 출력**: `new branch -> feature/intro -> feature/intro` 안내가 출력되며, GitHub 저장소 상단 브랜치 드롭다운에도 `feature/intro`가 새로 나타납니다.
- **확인 포인트**: `main`은 그대로 두고 `feature/intro` 브랜치만 GitHub에 올라갔는지 확인합니다.

---

### 14단계: GitHub 웹에서 Pull Request(PR) 생성하기

내 작업 브랜치(`feature/intro`)의 내용을 `main` 브랜치에 합쳐 달라고 공식 요청서를 작성합니다.

- **Pull Request(PR)란?**: "내가 작업한 브랜치를 `main`으로 당겨서(`Pull`) 합쳐 주세요(`Request`)"라고 팀원이나 관리자에게 검토를 요청하는 절차입니다.

1. GitHub 저장소 상단에 나타난 노란색 안내 배너의 **`Compare & pull request`** 버튼을 클릭합니다. (배너가 안 보이면 **`Pull requests`** 탭 → **`New pull request`** 클릭)
2. 상단 방향이 <strong>`base: main`</strong> ← <strong>`compare: feature/intro`</strong>로 되어 있는지 확인합니다.
3. PR 제목과 "어떤 파일을 왜 추가했는지" 간단한 설명을 적은 뒤 <strong>`Create pull request`</strong>를 클릭합니다.

- **확인 포인트**: 열린 PR 페이지에서 `Able to merge`(충돌 없이 병합 가능) 초록색 표시가 보이면 성공입니다.

---

### 15단계: 코드 리뷰 및 PR 병합(`Merge`)하기

팀원(또는 혼자 실습 시 본인)이 변경된 코드를 줄 단위로 확인하고, 문제가 없으면 `main`으로 합칩니다.

- **코드 리뷰(`Code Review`)란?**: 합치기 전에 변경된 코드를 함께 읽어 보며 오타나 버그를 미리 찾는 과정입니다.

1. PR 화면의 **`Files changed`** 탭을 눌러 바뀐 내용을 확인합니다. (코드 줄 번호 앞 **`+`** 버튼을 누르면 해당 줄에 리뷰 코멘트를 남길 수 있습니다.)
2. **`Conversation`** 탭으로 돌아와 **`Merge pull request`** → <strong>`Confirm merge`</strong>를 클릭해 `main`에 병합합니다.
3. 병합 완료 후 나타나는 **`Delete branch`** 버튼을 눌러 GitHub 쪽의 완료된 작업 브랜치를 정리합니다.

- **예상 출력**: PR 상태가 보라색 **`Merged`** 배지로 바뀝니다.
- **확인 포인트**: GitHub 저장소 `Code` 탭(`main` 브랜치)에서 `intro.txt`가 보이면 성공입니다.

---

### 16단계: 로컬 `main` 브랜치로 돌아와 최신 내용 받아오기

> [!IMPORTANT]
> **주의**: GitHub 웹에서 PR을 병합했더라도 **내 컴퓨터의 `main` 브랜치는 아직 구버전**입니다. 반드시 로컬 `main`으로 돌아와 `pull`을 받아야 합니다.

```bash
# 1) 내 컴퓨터의 main 브랜치로 이동
git switch main

# 2) GitHub의 병합된 최신 main 내용을 내려받기
git pull origin main
```

- **예상 출력**: `intro.txt`가 내 컴퓨터의 `main` 브랜치 폴더에도 생성됩니다.
- **확인 포인트**: `ls`를 입력했을 때 `intro.txt`가 보이면 로컬 `main` 최신화 완료입니다.

---

### 17단계: 사용이 끝난 로컬 작업 브랜치 정리하기

이미 `main`에 안전하게 합쳐진 작업 브랜치(`feature/intro`)를 내 컴퓨터에서도 깔끔하게 삭제합니다.

```bash
git branch -d feature/intro
git branch
```

- **예상 출력**: `Deleted branch feature/intro` 메시지가 나오고, `git branch` 목록에 `* main`만 남습니다.
- **확인 포인트**: `main`만 깨끗하게 남고 다음 작업을 시작할 준비가 되었으면 17단계 전체 실습 완료입니다!

---
## 패닉 탈출 & 트러블슈팅 가이드

GitHub 원격 저장소와 브랜치를 다루다 보면 누구나 마주치는 4가지 대표 위기 상황과 안전한 해결 방법입니다.

### 상황 1. `git push`를 했는데 `rejected (fetch first)` 오류가 나며 거절당했어요!

- **원인**: 내 컴퓨터에 없는 최신 커밋이 이미 GitHub(`origin`)에 올라와 있는 상태입니다.
- **해결 방법**: 먼저 `pull`로 원격 변경 내역을 받아 합친 뒤 다시 `push`합니다.

```bash
git pull origin main
# (충돌이 없다면 바로 아래 명령으로 다시 push)
git push -u origin main
```

### 상황 2. `git pull` 또는 PR에서 <strong>병합 충돌(`CONFLICT`)</strong>이 났고 파일 안에 `<<<<<<<` 기호가 생겼어요!

- **원인**: 같은 파일의 **같은 줄**을 두 사람이(또는 두 브랜치에서) 서로 다르게 고쳐서 Git이 어느 쪽을 남길지 스스로 결정하지 못한 것입니다.
- **해결 방법 (3단계)**:
  1. 충돌이 난 파일을 열어 아래 표식(충돌 마커)을 찾습니다.

```text
<<<<<<< HEAD
내 컴퓨터에서 고친 내용
=======
GitHub(상대방)에서 고친 내용
>>>>>>> origin/main
```

  2. 남기고 싶은 최종 내용만 남기고 `<<<<<<< HEAD`, `=======`, `>>>>>>> origin/main` **세 줄의 기호를 완전히 지웁니다**.
  3. 수정한 파일을 다시 `add` → `commit` → `push`합니다.

```bash
git add <충돌난_파일명>
git commit -m "해결 : 병합 충돌 정리"
git push -u origin main
```

### 상황 3. 새 브랜치를 안 만들고 실수로 `main`에 바로 커밋해 버렸어요!

- **원인**: `git switch`를 잊은 채 `main`에서 작업하고 커밋한 경우입니다. (`push`만 아직 안 했다면 아주 쉽게 분리할 수 있습니다.)
- **즉각 분리 방법 (작업 내용 100% 보존)**:

```bash
# 1) 현재 내 커밋이 담긴 새 작업 브랜치를 즉시 생성
git switch -c feature/rescue

# 2) main으로 돌아와 원격(origin/main)과 똑같은 깨끗한 상태로 되돌리기
git switch main
git reset --hard origin/main

# 3) 아까 만든 새 브랜치로 이동해 작업 계속하기
git switch feature/rescue
```

### 상황 4. `Authentication failed` 인증 오류나 `Repository not found` 주소 오류가 나요!

- **원인**: GitHub 비밀번호를 입력했거나(PAT 필요), `origin` 주소에 오타가 있는 경우입니다.
- **즉각 해결 방법**:
  - `git remote -v`로 주소 철자를 확인하고, 오타가 있다면 `git remote remove origin` 후 `git remote add origin <올바른_주소>`로 다시 연결합니다.
  - 인증 창이 다시 필요할 때는 Windows 자격 증명 관리자(또는 macOS 키체인)에서 기존 `git:https://github.com` 항목을 지운 뒤 `git push`를 다시 실행해 GCM 브라우저 로그인을 새로 진행합니다.

---

## 다음 대단원(3단계: 브랜치 전략) 미리보기

지금까지 **대단원 2단계**에서 GitHub 원격 저장소 연결과 기본적인 1인/팀 PR 협업 사이클을 모두 익혔습니다. 다음 **대단원 3단계**([브랜치 전략 단계별 실습 교안](branching-strategies-guide.md))에서는 실무 팀 프로젝트에서 브랜치를 체계적으로 운영하는 **브랜치 전략**과 고급 도구들을 배우게 됩니다.

| 주제 / 명령어 | 한 줄 역할 설명 | 언제 배우게 되나요? |
|---|---|---|
| `GitHub Flow vs. Git Flow` | 빠른 배포용 단순 전략(`GitHub Flow`)과 출시/긴급수정 분리 전략(`Git Flow`)의 차이를 이해합니다. | 대단원 3단계 (브랜치 전략) |
| `git stash` | 아직 커밋하기 애매한 수정사항을 임시 서랍에 잠시 치워 둡니다. | 대단원 3단계 (브랜치 전략) |
| `git rebase` | 다른 브랜치의 최신 변경 위로 내 커밋 줄기를 깔끔하게 다시 쌓습니다. | 대단원 3단계 (브랜치 전략) |
| `git cherry-pick` | 다른 브랜치에 있는 특정 커밋 하나만 콕 집어서 내 브랜치로 가져옵니다. | 대단원 3단계 (브랜치 전략) |
