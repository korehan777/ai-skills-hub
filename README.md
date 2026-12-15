# AI Skills Hub

Claude Code와 OpenAI Codex에서 함께 쓰는 스킬 모음. 각 스킬은 `skills/<이름>/` 폴더 하나이고, `SKILL.md`(공통)와 `agents/openai.yaml`(Codex용 표시 정보)을 담는다.

대부분의 스킬은 모든 기기에 기본으로 깔린다. [optional.txt](optional.txt)에 적힌 **선택 묶음**(지금은 superpowers, orca, orca-legacy)은 기기마다 켜야 깔린다([선택 묶음 켜기](#선택-묶음-켜기-includetxt)).

## 스킬

| 이름 | 하는 일 |
|---|---|
| [grill-me](skills/grill-me/SKILL.md) | 계획·설계를 다듬는 집요한 인터뷰. 실제 질문은 짝 스킬 [grilling](skills/grilling/SKILL.md)이 하므로 함께 설치 |
| [pdf-hanmarkup](skills/pdf-hanmarkup/SKILL.md) | PDF에 문학 작품 분석 표시(밑줄·도형·묶음선·화살표·주석)와 표·흐름도·관계도 그리기 |
| [playground](skills/playground/SKILL.md) | 조작 패널·실시간 미리보기·프롬프트 복사가 있는 HTML 플레이그라운드 만들기 |
| [karpathy-guidelines](skills/karpathy-guidelines/SKILL.md) | 코드를 짜거나 고칠 때 흔한 실수를 막는 행동 지침(가정 밝히기·단순하게·필요한 곳만·검증 기준) |
| [diagnosing-bugs](skills/diagnosing-bugs/SKILL.md) | 어려운 버그 진단: 재현 장치부터 만들고, 가설·고치기·정리까지 |
| [tdd](skills/tdd/SKILL.md) | 테스트를 먼저 쓰고 구현하기(한 번에 한 조각씩) |
| [verification-before-completion](skills/verification-before-completion/SKILL.md) | 검사 명령을 실제로 돌려 보기 전엔 "다 됐다·고쳤다·통과"라고 말하지 못하게 막기 |
| [prototype](skills/prototype/SKILL.md) | 본 작업 전에 로직·화면을 확인하는 버릴 시제품 만들기 |
| [handoff](skills/handoff/SKILL.md) | 지금 대화를 다음 세션·다른 기기에서 이어 갈 인계 문서로 정리 |
| [find-skills](skills/find-skills/SKILL.md) | 하고 싶은 일에 맞는 스킬을 찾아 주고 설치 명령까지 안내 |
| [agent-browser](skills/agent-browser/SKILL.md) | AI가 브라우저를 직접 조작(페이지 열기·클릭·입력·스크린샷·자료 추출). 별도 프로그램 필요 |
| [hyperframes-cli](skills/hyperframes-cli/SKILL.md) | HTML로 영상을 만드는 HyperFrames의 명령 실행(검사·미리보기·렌더). 짝 스킬 [hyperframes](skills/hyperframes/SKILL.md)와 함께 설치 |
| [code-simplifier](skills/code-simplifier/SKILL.md) | (직접 부를 때만) 최근 고친 코드를 동작은 그대로 두고 읽기 쉽게 다듬기(중첩 줄이기·뻔한 주석·쓸데없는 감싸기 함수 정리) |
| [deslop](skills/deslop/SKILL.md) | (직접 부를 때만) AI가 남긴 군더더기(뻔한 주석·과잉 try/catch·억지 타입 변환)만 변경분에서 걷어내기 |
| [code-simplification](skills/code-simplification/SKILL.md) | (직접 부를 때만) 코드가 왜 있는지 먼저 확인하고, 한 번에 하나씩 테스트로 확인하며 안전하게 단순화 |
| [performance-optimization](skills/performance-optimization/SKILL.md) | (직접 부를 때만) 먼저 재고, 가장 느린 곳 하나만 고치고, 다시 재서 빨라졌을 때만 남기기. 서버의 DB 조회·캐시·연결 문제까지 |
| [observability-and-instrumentation](skills/observability-and-instrumentation/SKILL.md) | (직접 부를 때만) 운영 중 동작이 보이도록 기록·수치·경보를 심기. 어디가 느린지·왜 멈췄는지 모를 때 먼저 |
| [regression-guard](skills/regression-guard/SKILL.md) | (직접 부를 때만) 어제 되던 기능이 오늘 깨졌을 때(회귀): 원인을 가르고, 고치기 전에 회귀 테스트를 걸고, 다시 안 오게 막기 |
| **superpowers 묶음** (선택, 14개) | 계획→TDD→리뷰→마무리까지 개발 순서를 강제하는 스킬 묶음. 기본으로 꺼져 있다. [superpowers 묶음 사용법](#superpowers-묶음-사용법-선택) |
| **orca 묶음** (선택, 9개 + 옛 이름 2개) | Orca 앱(여러 코딩 에이전트를 병렬로 돌리는 작업 환경)을 AI가 조작하게 하는 스킬. **저장만 해 두었고 기본으로 깔리지 않는다.** [Orca 묶음 안내](#orca-묶음-안내-선택-저장만)

## 설치

### 권장: 동기화 스크립트 (기기마다 실행)

맥, 윈도우 데스크톱, 노트북처럼 여러 기기를 쓸 때는 기기마다 아래 스크립트를 실행한다. 스크립트는 GitHub 최신본을 받은 뒤, hub의 스킬을 Claude Code(`~/.claude/skills`)와 Codex(`~/.agents/skills`)에 설치·갱신한다.

- 바뀐 스킬만 다시 복사하고, hub에서 빠진 스킬은 지운다.
- `ar_s`처럼 hub에 없는 스킬 폴더는 건드리지 않는다.
- 선택 묶음(`optional.txt`, 지금은 superpowers, orca, orca-legacy)은 그 기기의 `include.txt`에 적었을 때만 깐다.

**처음 한 번 (기기마다)**

윈도우 데스크톱·노트북 (PowerShell):

```powershell
New-Item -ItemType Directory -Force "$env:USERPROFILE\GitHub" | Out-Null
cd "$env:USERPROFILE\GitHub"
git clone https://github.com/korehan777/ai-skills-hub.git
powershell -ExecutionPolicy Bypass -File "$env:USERPROFILE\GitHub\ai-skills-hub\scripts\sync.ps1"
```

맥 (터미널):

```bash
mkdir -p ~/GitHub && cd ~/GitHub
git clone https://github.com/korehan777/ai-skills-hub.git
bash ~/GitHub/ai-skills-hub/scripts/sync.sh
```

**그 뒤로: hub에 스킬이 추가되거나 바뀌었을 때 (기기마다)**

| | 명령 |
|---|---|
| 윈도우 | `powershell -ExecutionPolicy Bypass -File "$env:USERPROFILE\GitHub\ai-skills-hub\scripts\sync.ps1"` |
| 맥 | `bash ~/GitHub/ai-skills-hub/scripts/sync.sh` |

최신본 받기(`git pull`)까지 스크립트가 하므로 따로 하지 않아도 된다. Claude Code·Codex는 새 세션부터 반영한다.

**기기마다 빼고 싶은 스킬: 제외 목록**

처음 실행하면 기기마다 제외 목록 파일이 생긴다. 이 파일은 그 기기에만 있고 GitHub에 올라가지 않는다.

| | 파일 | 여는 명령 |
|---|---|---|
| 윈도우 | `%USERPROFILE%\.ai-skills-hub\exclude.txt` | `notepad "$env:USERPROFILE\.ai-skills-hub\exclude.txt"` |
| 맥 | `~/.ai-skills-hub/exclude.txt` | `open -e ~/.ai-skills-hub/exclude.txt` |

그 기기에 깔지 않을 스킬 이름을 한 줄에 하나씩 적고 스크립트를 다시 실행한다.

- 이미 깔린 스킬은 지워진다.
- 목록에서 이름을 빼고 다시 실행하면 다시 깔린다.

```text
# 보기: Claude in Chrome을 쓰고, FFmpeg가 없는 기기
agent-browser
hyperframes
hyperframes-cli
```

#### 선택 묶음 켜기: include.txt

[optional.txt](optional.txt)에 적힌 스킬은 기본으로 깔리지 않는다. 쓰고 싶은 기기에서만 켠다. 스크립트를 실행하면 기기마다 켜기 목록 파일이 생긴다(제외 목록처럼 그 기기에만 있다).

| | 파일 | 여는 명령 |
|---|---|---|
| 윈도우 | `%USERPROFILE%\.ai-skills-hub\include.txt` | `notepad "$env:USERPROFILE\.ai-skills-hub\include.txt"` |
| 맥 | `~/.ai-skills-hub/include.txt` | `open -e ~/.ai-skills-hub/include.txt` |

묶음 이름(`superpowers`)을 적으면 묶음 전체가, 스킬 이름(`writing-plans`)을 적으면 그 스킬만 깔린다. 적은 뒤 스크립트를 다시 실행한다. 줄을 지우거나 앞에 `#`을 붙이고 다시 실행하면 그 기기에서 지워진다. 묶음을 켜고 그중 몇 개만 빼려면 빼고 싶은 이름을 제외 목록(`exclude.txt`)에 적는다(제외가 이긴다).

```text
# 보기: superpowers 전체를 켜되, 이미 tdd를 쓰니 test-driven-development는 뺀다
# include.txt
superpowers
# exclude.txt
test-driven-development
```

**옵션**

| 윈도우 | 맥 | 하는 일 |
|---|---|---|
| `-DryRun` | `--dry-run` | 무엇을 할지 보여 주기만 하고 아무것도 바꾸지 않는다 |
| `-NoPull` | `--no-pull` | GitHub에서 최신본을 받지 않고 지금 있는 것으로만 맞춘다 |
| `-Target claude` / `codex` | `--target claude` / `codex` | 한쪽에만 설치한다 (기본은 둘 다) |
| `-HomeDir <폴더>` | `--home <폴더>` | 시험용. 홈 폴더 대신 그 폴더 아래에서만 작업한다 |

**알아 둘 점**

- 이 기기의 저장소에 커밋하지 않은 변경이 있으면 경고만 하고 진행한다.
- 다른 기기에서 올린 변경과 충돌해 `git pull`이 실패하면 멈춘다. 그 기기의 변경을 정리한 뒤 다시 실행한다.
- Codex의 예전 스킬 위치 `~/.codex/skills`에 hub 스킬 복사본이 있으면 지운다. Codex가 두 위치를 다 읽어 목록에 두 번 뜨기 때문이다.
- 스킬이 쓰는 프로그램(Node.js, FFmpeg, agent-browser, PyMuPDF 등)은 설치하지 않는다. 각 스킬 절의 준비물을 따로 설치한다.

### 손으로 복사하기

스크립트 없이 스킬 하나만 넣을 때는 스킬 폴더를 통째로 사용자 스킬 폴더에 복사한다.

| | Claude Code | OpenAI Codex |
|---|---|---|
| 맥·리눅스 | `~/.claude/skills/<이름>/` | `~/.agents/skills/<이름>/` |
| 윈도우 | `%USERPROFILE%\.claude\skills\<이름>\` | `%USERPROFILE%\.agents\skills\<이름>\` |

맥·리눅스:

```bash
git clone https://github.com/korehan777/ai-skills-hub.git
mkdir -p ~/.claude/skills ~/.agents/skills
cp -R ai-skills-hub/skills/pdf-hanmarkup ~/.claude/skills/
cp -R ai-skills-hub/skills/pdf-hanmarkup ~/.agents/skills/
```

윈도우(PowerShell):

```powershell
git clone https://github.com/korehan777/ai-skills-hub.git
New-Item -ItemType Directory -Force "$env:USERPROFILE\.claude\skills", "$env:USERPROFILE\.agents\skills" | Out-Null
Copy-Item -Recurse ai-skills-hub\skills\pdf-hanmarkup "$env:USERPROFILE\.claude\skills\"
Copy-Item -Recurse ai-skills-hub\skills\pdf-hanmarkup "$env:USERPROFILE\.agents\skills\"
```

복사한 뒤 새 세션을 열면 스킬이 잡힌다.

> Codex의 공식 개인 스킬 위치는 `~/.agents/skills`이다. 예전 위치 `~/.codex/skills`도 아직 읽지만 앞으로 빠질 수 있다. 같은 스킬을 두 곳에 다 넣지 않는다.

## 제거

**동기화 스크립트를 쓰는 기기**에서는 제외 목록(`exclude.txt`)에 스킬 이름을 적고 스크립트를 다시 실행한다. 손으로 폴더만 지우면 다음 동기화 때 다시 깔린다.

**손으로 지울 때**: 스킬은 폴더 하나이므로 그 폴더를 지우면 제거된다. 지운 뒤 새 세션을 열면 목록에서 사라진다(이미 열려 있는 세션에는 끝날 때까지 남아 보일 수 있다). 아래는 `pdf-hanmarkup`을 지우는 보기이고, 다른 스킬은 이름만 바꾸면 된다.

맥·리눅스:

```bash
rm -rf ~/.claude/skills/pdf-hanmarkup
rm -rf ~/.agents/skills/pdf-hanmarkup
```

윈도우(PowerShell):

```powershell
Remove-Item -Recurse -Force "$env:USERPROFILE\.claude\skills\pdf-hanmarkup"
Remove-Item -Recurse -Force "$env:USERPROFILE\.agents\skills\pdf-hanmarkup"
```

이 저장소에서도 없애려면 내려받은 저장소 폴더 안에서 실행하고, 위 스킬 표에서 그 줄도 지운다. 커밋 기록에는 남으므로 나중에 되살릴 수 있다.

```bash
git rm -r skills/pdf-hanmarkup
git commit -m "Remove pdf-hanmarkup skill"
git push origin main
```

참고:

- 저장소에 남겨 두면 컴퓨터에서 지워도 언제든 다시 복사해 설치할 수 있다. 잠시 안 쓰는 정도라면 컴퓨터 쪽만 지운다.
- `pip`로 설치한 PyMuPDF는 스킬과 별개라 그대로 남는다. 다른 작업에서 쓰고 있을 수 있으니 따로 확인하고 지운다.

## pdf-hanmarkup 준비물

파이썬 3.9 이상과 PyMuPDF.

```bash
pip install pymupdf fonttools
```

## playground 사용법

준비물은 따로 없다. 결과물은 HTML 파일 하나이고, 브라우저로 연다.

| | 부르는 법 |
|---|---|
| Claude Code | `/playground 요청 내용` |
| OpenAI Codex | `$playground 요청 내용` (또는 `/skills`에서 고르기) |

"플레이그라운드 만들어 줘"처럼 말하면 이름을 대지 않아도 쓴다.

```text
/playground 우리 사이트 상품 카드 디자인을 조절할 수 있는 플레이그라운드를 만들어 줘. 카드 크기, 모서리 둥글기, 그림자, 글꼴 크기를 바꿔 볼 수 있게.
/playground 「님의 침묵」 감상 수업용 개념 지도 플레이그라운드를 만들어 줘. 역설·만남과 이별·님의 의미를 노드로 잇게.
```

1. AI가 HTML 파일을 만들어 기본 브라우저로 연다(맥 `open`, 윈도우 `Start-Process`, 리눅스 `xdg-open`).
2. 왼쪽 조작 패널로 고치면 오른쪽 미리보기가 바로 바뀐다. 프리셋도 3~5개 들어 있다.
3. 원하는 모습이 되면 아래쪽 프롬프트를 **복사**해 AI 대화창에 붙여 넣는다.

템플릿 6종(`references/`): 디자인, 데이터 질의, 개념 지도, 문서 검토, 코드 변경 검토, 코드 구조 지도. 화면 글자와 프롬프트는 요청한 언어로 만든다.

제거는 위 [제거](#제거)에서 `pdf-hanmarkup`을 `playground`로 바꿔 실행한다.

앤트로픽 공식 플러그인 `playground@claude-plugins-official`(Apache-2.0)을 이 저장소 형식에 맞게 고친 것이다. 바뀐 점은 [NOTICE.txt](skills/playground/NOTICE.txt)에 있다. 공식 플러그인을 이미 설치했다면 같은 이름이 두 개가 되니 하나만 남긴다(`/plugin uninstall playground@claude-plugins-official`).

## karpathy-guidelines 사용법

준비물은 따로 없다. 안드레이 카파시가 지적한 LLM 코딩의 흔한 실수를 막는 지침 네 가지를 AI에게 지키게 한다.

| 원칙 | 뜻 |
|---|---|
| 1. 코딩 전에 생각하기 | 가정을 밝히고, 해석이 여럿이면 고르지 말고 내보이고, 헷갈리면 멈추고 묻는다 |
| 2. 단순함 먼저 | 요청한 것만, 가장 적은 코드로. 쓰지도 않을 추상화·설정·예외 처리를 넣지 않는다 |
| 3. 필요한 곳만 고치기 | 요청과 관계없는 코드·주석·서식은 손대지 않는다. 자기가 만든 찌꺼기만 치운다 |
| 4. 목표 중심 실행 | "고쳐 줘"를 "재현 테스트를 만들고 통과시키기"처럼 확인할 수 있는 목표로 바꿔 끝까지 검증한다 |

원칙별 전후 비교 예시는 [references/examples.md](skills/karpathy-guidelines/references/examples.md)에 있다. 지침은 속도보다 신중함 쪽으로 기울어 있어서, 아주 간단한 일에서는 질문이 늘 수 있다.

### 두 가지 방식 중 하나를 고른다

| | A. 스킬로 설치 | B. 지침 파일에 넣기 |
|---|---|---|
| 언제 적용되나 | 코드 작업일 때만 AI가 골라서 읽는다 | 세션마다 처음부터 늘 읽는다 |
| 장점 | 평소 대화에 끼어들지 않는다. 토큰을 아낀다 | 빠뜨릴 일이 없다. 프로젝트에 넣으면 팀 전체가 같이 쓴다 |
| Claude | `~/.claude/skills/` (Claude Code), 앱에 zip 업로드 | `CLAUDE.md` |
| OpenAI | `~/.agents/skills/` (Codex), ChatGPT에 zip 업로드 | `AGENTS.md` (Codex), ChatGPT 프로젝트 지침 |

**둘 다 하지는 않는다.** 같은 지침이 두 번 들어가 토큰만 쓴다. 잘 모르겠으면 A부터 쓰고, 지침을 자꾸 안 지킨다 싶으면 B로 바꾼다.

### A. 스킬로 설치

**Claude Code·Codex**: 위 [설치](#설치)에서 `pdf-hanmarkup`을 `karpathy-guidelines`로 바꿔 실행한다. 코드를 쓰거나 고치거나 검토하는 일을 시키면 이름을 대지 않아도 저절로 쓴다. 꼭 쓰게 하려면 직접 부른다.

| | 부르는 법 |
|---|---|
| Claude Code | `/karpathy-guidelines 할 일` |
| OpenAI Codex | `$karpathy-guidelines 할 일` (또는 `/skills`에서 고르기) |

```text
/karpathy-guidelines 이 파이썬 스크립트에서 파일명이 중복될 때 덮어쓰는 버그만 고쳐 줘.
```

**Claude 앱(claude.ai·데스크톱)과 ChatGPT**: 스킬 폴더를 zip으로 묶어 올린다. zip 안의 맨 위에 `karpathy-guidelines/` 폴더 하나가 있어야 한다.

```powershell
# 윈도우(PowerShell) — 내려받은 저장소의 바깥 폴더에서
Compress-Archive -Path ai-skills-hub\skills\karpathy-guidelines -DestinationPath karpathy-guidelines.zip
```

```bash
# 맥·리눅스
cd ai-skills-hub/skills && zip -r ../../karpathy-guidelines.zip karpathy-guidelines
```

- Claude 앱: **설정 → 기능(Capabilities) → 스킬(Skills)**에서 zip 업로드
- ChatGPT: **Skills → Create → Upload from your computer**에서 zip 업로드(회사·학교 워크스페이스는 관리자가 업로드를 허용해야 한다). 대화창에서 `@`로 불러 쓴다.

### B. 지침 파일에 넣기

붙여 넣을 내용은 [assets/guidelines.md](skills/karpathy-guidelines/assets/guidelines.md)에 준비해 두었다. 앞뒤에 `<!-- karpathy-guidelines:start -->`, `<!-- karpathy-guidelines:end -->` 표시가 있어서 나중에 이 부분만 깔끔하게 지울 수 있다.

어디에 넣느냐에 따라 적용 범위가 다르다.

| | 모든 프로젝트에 | 한 프로젝트에만 |
|---|---|---|
| Claude Code | `~/.claude/CLAUDE.md` | 프로젝트 맨 위 폴더의 `CLAUDE.md` (또는 `.claude/CLAUDE.md`) |
| OpenAI Codex | `~/.codex/AGENTS.md` | 저장소 맨 위 폴더의 `AGENTS.md` |

아래 명령은 파일 **끝에 덧붙인다**(기존 내용은 그대로). 파일이 없으면 새로 만든다. 내려받은 저장소의 바깥 폴더에서 실행하고, `$dst`(또는 `DST`)만 위 표의 경로로 바꾼다.

윈도우(PowerShell):

```powershell
$src = "ai-skills-hub\skills\karpathy-guidelines\assets\guidelines.md"
$dst = "$env:USERPROFILE\.claude\CLAUDE.md"      # Codex는 "$env:USERPROFILE\.codex\AGENTS.md"
New-Item -ItemType Directory -Force (Split-Path $dst) | Out-Null
[IO.File]::AppendAllText($dst, "`n" + [IO.File]::ReadAllText((Resolve-Path $src)))
```

맥·리눅스:

```bash
DST=~/.claude/CLAUDE.md                            # Codex는 ~/.codex/AGENTS.md
mkdir -p "$(dirname "$DST")"
printf '\n' >> "$DST"
cat ai-skills-hub/skills/karpathy-guidelines/assets/guidelines.md >> "$DST"
```

새 세션부터 적용된다. Claude Code는 `/memory`로, Codex는 `codex "Summarize the current instructions."`로 들어갔는지 확인할 수 있다.

**Claude와 Codex를 한 프로젝트에서 같이 쓴다면**: 지침을 `AGENTS.md`에만 넣고, `CLAUDE.md`에는 `@AGENTS.md` 한 줄만 적는다. Claude Code가 그 파일을 불러와 읽으므로 내용을 두 군데서 관리하지 않아도 된다.

**ChatGPT**: 파일을 읽지 않으므로 직접 붙여 넣는다. 코딩용 **프로젝트**를 만들어 프로젝트 지침(Instructions)에 `assets/guidelines.md`의 내용을 붙여 넣는다. 설정의 맞춤 지침(Custom instructions)에도 넣을 수 있지만 글자 수 제한이 있어 다 들어가지 않을 수 있고, 코딩과 무관한 대화에도 매번 적용된다.

### 제거

**A. 스킬로 설치했을 때**

- Claude Code·Codex: 위 [제거](#제거)에서 `pdf-hanmarkup`을 `karpathy-guidelines`로 바꿔 실행한다.
- Claude 앱: **설정 → 기능 → 스킬**에서 끄거나 삭제한다.
- ChatGPT: **Skills** 목록에서 karpathy-guidelines의 `•••` 메뉴로 삭제한다.

**B. 지침 파일에 넣었을 때** — 표시 사이의 부분만 지우고 나머지 내용은 남긴다. `$f`(또는 `F`)를 넣었던 파일 경로로 바꾼다.

윈도우(PowerShell):

```powershell
$f = "$env:USERPROFILE\.claude\CLAUDE.md"         # Codex는 "$env:USERPROFILE\.codex\AGENTS.md"
$t = [IO.File]::ReadAllText($f)
$t = [regex]::Replace($t, '(?s)\r?\n?<!-- karpathy-guidelines:start -->.*?<!-- karpathy-guidelines:end -->\r?\n?', '')
[IO.File]::WriteAllText($f, $t)
```

맥·리눅스:

```bash
F=~/.claude/CLAUDE.md                              # Codex는 ~/.codex/AGENTS.md
perl -0pi -e 's/\n?<!-- karpathy-guidelines:start -->.*?<!-- karpathy-guidelines:end -->\n?//s' "$F"
```

메모장 등으로 열어 두 표시와 그 사이를 직접 지워도 된다. 파일에 다른 내용이 없었다면 파일째 지워도 된다. ChatGPT 프로젝트 지침에 붙여 넣었다면 그 부분을 지운다. `@AGENTS.md` 줄을 넣었다면 그 줄도 지운다.

### 출처

Claude Code 플러그인 `andrej-karpathy-skills@karpathy-skills`([forrestchang/andrej-karpathy-skills](https://github.com/forrestchang/andrej-karpathy-skills), MIT)의 스킬과 CLAUDE.md를 이 저장소 형식에 맞게 옮긴 것이다. 카파시 본인이 만들거나 보증한 것은 아니다. 바뀐 점은 [NOTICE.txt](skills/karpathy-guidelines/NOTICE.txt)에 있다. 플러그인판을 이미 설치했다면 같은 지침이 두 번 잡히니 하나만 남긴다(`/plugin uninstall andrej-karpathy-skills@karpathy-skills`).

## 코딩 스킬 사용법 (diagnosing-bugs·tdd·verification-before-completion·prototype·handoff)

코드를 짤 때 AI가 흔히 빠지는 함정(추측으로 고치기, 검사 없이 "다 됐다" 하기, 계획 없이 크게 짜기, 세션이 끊기면 맥락 잃기)을 막는 다섯 스킬이다. 준비물은 따로 없다. 동기화 스크립트를 쓰는 기기라면 다음 실행 때 저절로 깔린다. 손으로 넣을 때는 위 [설치](#설치)에서 `pdf-hanmarkup`을 스킬 이름으로 바꿔 실행한다.

| 스킬 | 언제 | 이름을 안 대도 쓰나 |
|---|---|---|
| diagnosing-bugs | 에러가 나거나, 결과가 이상하거나, 느려졌을 때 | 쓴다 ("디버그해 줘", "이거 고장 났어") |
| tdd | 새 기능이나 버그 수정을 테스트부터 할 때 | 쓴다 ("TDD로", "테스트 먼저") |
| verification-before-completion | AI가 완료·통과라고 말하기 직전, 커밋·PR 직전 | 쓴다 (늘 저절로) |
| prototype | 본 작업 전에 로직이나 화면 모양을 먼저 확인할 때 | 쓴다 ("시제품", "먼저 모양만 보자") |
| handoff | 세션을 마치거나 기기를 바꿀 때 | **안 쓴다. 직접 불러야 한다** |

| | 부르는 법 |
|---|---|
| Claude Code | `/스킬이름 할 일` |
| OpenAI Codex | `$스킬이름 할 일` (또는 `/skills`에서 고르기) |

```text
/diagnosing-bugs 카페 등급 점검 스크립트가 3월 집계에서만 첨부글 수를 0으로 센다. 원인 찾아 고쳐 줘.
/tdd 파일명이 입력 규정에 맞는지 검사하는 함수를 테스트부터 만들어 줘.
/prototype 세트 목록을 보여 주는 화면을 두세 가지 모양의 시제품으로 보여 줘.
/handoff 내일 노트북에서 HWPX 빌더 정리를 이어 간다.
```

한 작업에서 함께 쓰면 이런 순서가 된다: grill-me(계획 다듬기) → prototype(미리 확인) → tdd(구현) → diagnosing-bugs(막힐 때) → verification-before-completion(끝내기 전 검사) → handoff(세션 마칠 때).

### 스킬별로 알아 둘 점

**diagnosing-bugs**
- 버그를 그대로 재현해 실패를 보여 주는 명령(빨간불이 켜지는 명령)을 먼저 만든다. 그 전에는 원인을 짐작하지 않는다. 처음엔 느려 보여도 헛손질이 줄어든다.
- 가설 3~5개를 순위를 매겨 보여 준다. 짚이는 게 있으면 말해 주면 되고, 답이 없으면 그대로 진행한다.
- 디버그용 출력에는 `[DEBUG-a4f2]` 같은 표시를 달고, 끝나면 모두 지운 뒤 끝났다고 한다.
- 사람이 직접 눌러 봐야 하는 버그에만 `scripts/hitl-loop.template.sh`(bash 스크립트)를 쓴다. 윈도우에서는 Git Bash가 있어야 한다(Claude Code는 이미 Git Bash를 쓴다).

**tdd**
- 테스트를 쓰기 전에 "어느 접점(밖에서 쓰는 함수·명령)을 테스트할지" 먼저 묻는다. 이 질문에 답해야 진행한다.
- 테스트 하나 → 구현 하나씩 번갈아 간다. 테스트를 몰아서 먼저 다 쓰지 않는다.
- 원본에는 같은 저자의 다른 스킬(codebase-design, code-review)을 가리키는 문장이 있지만, 이 저장소에는 넣지 않았다. 없어도 동작한다.

**verification-before-completion**
- 직접 부를 일은 거의 없다. AI가 "다 됐다", "고쳤다", "테스트 통과"라고 말하기 전에 검사 명령을 그 자리에서 다시 돌리고, 그 출력을 근거로만 보고하게 한다.
- 눈으로 봐야 아는 결과(문서 모양, 화면 배치)는 이 스킬이 대신 확인하지 못한다. 그런 것은 AI가 "확인이 필요하다"고 따로 알려야 한다.

**prototype**
- 로직을 확인하는 질문이면 더블클릭으로 여는 HTML 파일 하나를, 화면 모양을 보는 질문이면 여러 변형을 바꿔 볼 수 있는 페이지를 만든다.
- 버릴 코드라서 이름에 시제품이라고 표시하고, 테스트·예외 처리는 넣지 않는다.
- 원본은 끝난 시제품을 별도 브랜치에 커밋하고 이슈에 기록하라고 한다. 이슈 트래커를 쓰지 않으면 "브랜치에만 남겨 줘" 또는 "지워 줘"라고 하면 된다.

**handoff**
- 인계 문서는 그 컴퓨터의 임시 폴더(맥 `$TMPDIR`, 윈도우 `%TEMP%`)에 저장된다. 프로젝트 폴더를 어지럽히지 않으려는 원본의 설계다.
- 임시 폴더는 그 기기에서만 보인다. 다른 기기에서 이어 가려면 만든 뒤 "그 문서를 ○○ 폴더로 복사해 줘"라고 해서 기기 사이에 동기화되는 폴더(구글 드라이브, Obsidian 보관함 등)로 옮긴다.
- 새 세션에서는 "인계 문서 `<경로>`를 읽고 이어 가자"라고 시작한다. 문서에는 다음 세션에서 쓸 스킬 추천도 들어 있다.
- 비밀번호·API 키 같은 민감 정보는 문서에 넣지 않는다.

### grill-me와 grilling

grill-me는 "grilling 스킬을 불러라"는 한 줄짜리 입구이고, 실제 질문은 grilling이 한다. 둘을 함께 깔아야 한다. 동기화 스크립트는 둘 다 깐다. 제외 목록에 넣을 때도 둘 다 넣는다.

- grill-me: 직접 부를 때만 쓴다 (`/grill-me 계획 내용`, Codex는 `$grill-me`).
- grilling: "grill me", "이 계획 검증해 줘"처럼 말하면 저절로 쓴다. 질문은 한 차례에 번호를 매겨 몇 개씩, 각각 추천 답과 함께 나온다. "예"라고 답하면 추천 답을 받아들인 것이 된다.

### 제거

동기화 스크립트를 쓰는 기기는 제외 목록에 이름을 적고 다시 실행한다. 손으로 지울 때는 위 [제거](#제거)에서 `pdf-hanmarkup`을 스킬 이름으로 바꿔 실행한다. 다섯 개를 한꺼번에 지우려면:

맥:

```bash
for s in diagnosing-bugs tdd verification-before-completion prototype handoff; do
  rm -rf ~/.claude/skills/$s ~/.agents/skills/$s
done
```

윈도우(PowerShell):

```powershell
foreach ($s in "diagnosing-bugs", "tdd", "verification-before-completion", "prototype", "handoff") {
  Remove-Item -Recurse -Force "$env:USERPROFILE\.claude\skills\$s", "$env:USERPROFILE\.agents\skills\$s" -ErrorAction SilentlyContinue
}
```

grill-me를 지울 때는 grilling도 함께 지운다(위 명령의 이름 자리에 `grill-me`, `grilling`). handoff로 만든 인계 문서는 임시 폴더에 남는데, 운영체제가 때가 되면 치운다.

### 출처

- diagnosing-bugs, tdd, prototype, handoff, grilling, grill-me: [mattpocock/skills](https://github.com/mattpocock/skills)(MIT). 스킬 본문은 그대로 두었고, Codex 설명만 한국어로 바꿨다. 바뀐 점은 각 폴더의 `NOTICE.txt`에 있다.
- verification-before-completion: [obra/superpowers](https://github.com/obra/superpowers)의 같은 이름 스킬(MIT). superpowers 전체가 아니라 이 스킬 하나만 가져왔다. 바뀐 점은 [NOTICE.txt](skills/verification-before-completion/NOTICE.txt)에 있다.
- 원본 플러그인(`npx skills add mattpocock/skills`, superpowers 플러그인)을 이미 설치했다면 같은 이름이 두 번 잡히니 하나만 남긴다.

## 컴퓨터에서 명령을 실행하는 스킬 공통 안내 (find-skills·agent-browser·hyperframes)

이 세 스킬은 AI가 **내 컴퓨터에서 명령(`npx`, CLI)을 실행**해야 동작한다. 그래서 쓸 수 있는 곳이 정해져 있다.

| | 쓸 수 있음 | 쓸 수 없음 |
|---|---|---|
| Claude | Claude Code (터미널, VS Code, Claude 데스크톱 앱의 Code) | claude.ai 웹·모바일 채팅에 zip 업로드 |
| OpenAI | Codex (CLI, IDE 확장, Codex 앱·ChatGPT 데스크톱 앱 안의 Codex) | ChatGPT 웹·모바일 채팅에 zip 업로드 |

Codex가 없다면 Codex 앱을 받거나, 터미널에서 `npm i -g @openai/codex`로 CLI를 설치한다(맥·윈도우 같음). Codex가 명령 실행이나 인터넷 접속 승인을 물으면 허용해야 진행된다.

동기화 스크립트를 쓰는 기기라면 아래 각 절의 "설치"와 "제거"의 스킬 폴더 부분은 스크립트가 대신한다(제거는 제외 목록에 적고 다시 실행). 준비물(프로그램) 설치와 프로그램 제거만 직접 한다. 손으로 설치할 때는 이 저장소를 먼저 내려받는다. 이미 받았다면 그 폴더에서 `git pull`로 최신본을 받는다.

```bash
git clone https://github.com/korehan777/ai-skills-hub.git
```

## find-skills 사용법

"이런 일 하는 스킬 있어?"라고 물으면 스킬 모음 사이트(skills.sh)와 `npx skills find`로 찾아, 설치 수·출처를 확인한 뒤 후보와 설치 명령을 알려 준다.

### 준비물

Node.js(`npx`가 들어 있다). 이미 있으면 건너뛴다(`node --version`으로 확인).

| 맥 | 윈도우(PowerShell) |
|---|---|
| `brew install node` | `winget install OpenJS.NodeJS.LTS` |

### 설치

맥:

```bash
mkdir -p ~/.claude/skills ~/.agents/skills
cp -R ai-skills-hub/skills/find-skills ~/.claude/skills/    # Claude Code
cp -R ai-skills-hub/skills/find-skills ~/.agents/skills/    # Codex
```

윈도우(PowerShell):

```powershell
New-Item -ItemType Directory -Force "$env:USERPROFILE\.claude\skills", "$env:USERPROFILE\.agents\skills" | Out-Null
Copy-Item -Recurse ai-skills-hub\skills\find-skills "$env:USERPROFILE\.claude\skills\"   # Claude Code
Copy-Item -Recurse ai-skills-hub\skills\find-skills "$env:USERPROFILE\.agents\skills\"   # Codex
```

쓰는 쪽에만 넣어도 된다. 새 세션부터 잡힌다.

### 쓰는 법

| | 부르는 법 |
|---|---|
| Claude Code | `/find-skills 찾는 내용` |
| OpenAI Codex | `$find-skills 찾는 내용` (또는 `/skills`에서 고르기) |

"~하는 스킬 있어?", "~ 도와줄 스킬 찾아 줘"처럼 말하면 이름을 대지 않아도 쓴다.

```text
/find-skills 한글(HWPX) 문서를 만들거나 고치는 스킬 있어?
$find-skills 유튜브 영상 자막을 정리하는 스킬 찾아 줘
```

- 찾은 스킬은 그 자리에서 `npx skills add <저장소@스킬> -g -y`로 바로 설치할 수도 있다. 이렇게 설치한 스킬은 이 저장소 밖에 깔리므로, 계속 쓸 스킬이면 "이 저장소에 옮겨 줘"라고 해서 여기 모아 두는 편이 관리하기 쉽다.
- 아무나 올린 스킬도 검색된다. 설치 수가 적거나 출처가 낯선 스킬은 내용을 먼저 확인한다.

### 제거

맥:

```bash
rm -rf ~/.claude/skills/find-skills ~/.agents/skills/find-skills
```

윈도우(PowerShell):

```powershell
Remove-Item -Recurse -Force "$env:USERPROFILE\.claude\skills\find-skills", "$env:USERPROFILE\.agents\skills\find-skills" -ErrorAction SilentlyContinue
```

`npx skills add`로 따로 설치한 스킬은 그대로 남는다. 목록은 `npx skills list -g`, 지우기는 `npx skills remove --global <스킬이름>`(맥·윈도우 같음). Node.js는 다른 데서도 쓰므로 그대로 둔다.

출처: [vercel-labs/skills](https://github.com/vercel-labs/skills)의 `find-skills`(MIT). 바뀐 점은 [NOTICE.txt](skills/find-skills/NOTICE.txt).

## agent-browser 사용법

AI가 크롬(Chrome for Testing)을 직접 띄워 페이지 열기·클릭·입력·스크린샷·자료 추출·웹앱 시험을 한다. 이 스킬은 안내문일 뿐이고, 실제 일은 **agent-browser 프로그램(CLI)**이 한다. 프로그램을 먼저 깔아야 한다.

> 주의: 이 스킬은 "브라우저 일에는 다른 도구보다 agent-browser를 먼저 쓰라"고 적혀 있다. 설치하면 Claude Code는 웹 작업에 Claude in Chrome(내 크롬, 내 로그인) 대신 이 별도 브라우저를 쓰려 한다. 내 크롬으로 하는 쪽이 좋다면 설치하지 않는다.

### 준비물

Node.js(위 find-skills 준비물과 같음)와 agent-browser 프로그램.

맥:

```bash
npm install -g agent-browser        # 또는 brew install agent-browser
agent-browser install               # 전용 크롬 내려받기(처음 한 번)
agent-browser --version             # 확인
```

윈도우(PowerShell):

```powershell
npm install -g agent-browser
agent-browser install               # 전용 크롬 내려받기(처음 한 번)
agent-browser --version             # 확인
```

### 설치

맥:

```bash
mkdir -p ~/.claude/skills ~/.agents/skills
cp -R ai-skills-hub/skills/agent-browser ~/.claude/skills/    # Claude Code
cp -R ai-skills-hub/skills/agent-browser ~/.agents/skills/    # Codex
```

윈도우(PowerShell):

```powershell
New-Item -ItemType Directory -Force "$env:USERPROFILE\.claude\skills", "$env:USERPROFILE\.agents\skills" | Out-Null
Copy-Item -Recurse ai-skills-hub\skills\agent-browser "$env:USERPROFILE\.claude\skills\"   # Claude Code
Copy-Item -Recurse ai-skills-hub\skills\agent-browser "$env:USERPROFILE\.agents\skills\"   # Codex
```

### 쓰는 법

| | 부르는 법 |
|---|---|
| Claude Code | `/agent-browser 할 일` |
| OpenAI Codex | `$agent-browser 할 일` (또는 `/skills`에서 고르기) |

"웹사이트 열어서 ~해 줘", "스크린샷 찍어 줘", "이 페이지에서 표를 뽑아 줘"처럼 말하면 저절로 쓴다.

```text
/agent-browser 기상청 날씨누리에서 서울 주간 예보를 열어 스크린샷으로 저장해 줘.
$agent-browser 우리 카페 첫 화면을 열어 깨진 링크가 있는지 점검해 줘.
```

AI는 먼저 `agent-browser skills get core`로 설치된 판에 맞는 자세한 사용법을 읽은 뒤 일한다. 전용 크롬은 내 크롬과 따로 돌아가므로 로그인이 필요한 사이트는 그 안에서 다시 로그인해야 한다(로그인 상태는 `~/.agent-browser`에 암호화해 저장).

### 제거

맥:

```bash
rm -rf ~/.claude/skills/agent-browser ~/.agents/skills/agent-browser   # 스킬
npm uninstall -g agent-browser          # 프로그램 (brew로 깔았다면 brew uninstall agent-browser)
rm -rf ~/.agent-browser                 # 전용 크롬·설정·저장된 로그인
```

윈도우(PowerShell):

```powershell
Remove-Item -Recurse -Force "$env:USERPROFILE\.claude\skills\agent-browser", "$env:USERPROFILE\.agents\skills\agent-browser" -ErrorAction SilentlyContinue   # 스킬
npm uninstall -g agent-browser          # 프로그램
Remove-Item -Recurse -Force "$env:USERPROFILE\.agent-browser"   # 전용 크롬·설정·저장된 로그인
```

마지막 줄은 저장해 둔 로그인 정보까지 지운다. 프로그램만 잠시 안 쓸 거라면 남겨 둔다.

출처: [vercel-labs/agent-browser](https://github.com/vercel-labs/agent-browser)의 `skills/agent-browser`(Apache-2.0). 바뀐 점은 [NOTICE.txt](skills/agent-browser/NOTICE.txt).

## hyperframes 사용법 (hyperframes-cli + hyperframes)

HeyGen이 만든 HyperFrames는 HTML로 장면을 짜서 MP4 영상으로 렌더하는 도구다. 홍보 영상·설명 영상·세로 쇼츠·자막·차트 애니메이션 등을 만든다.

- `hyperframes-cli`: HyperFrames 명령(만들기·검사·미리보기·렌더)을 다루는 스킬.
- `hyperframes`: 영상 만드는 규칙과 작업 순서를 담은 기본 스킬. **hyperframes-cli는 모든 명령을 이 폴더 안의 실행기(`hyperframes/scripts/plugin-cli.mjs`)로 돌리므로 둘을 반드시 같은 스킬 폴더에 나란히 설치한다.**

### 준비물

Node.js 22.19 이상과 FFmpeg. 영상용 크롬은 처음 쓸 때 저절로 내려받는다.

맥:

```bash
brew install node ffmpeg
node --version && ffmpeg -version | head -1    # 확인
```

윈도우(PowerShell):

```powershell
winget install OpenJS.NodeJS.LTS
winget install Gyan.FFmpeg
# 설치 뒤 PowerShell 창을 새로 열고 확인
node --version; ffmpeg -version | Select-Object -First 1
```

### 설치

두 폴더를 함께 복사한다.

맥:

```bash
mkdir -p ~/.claude/skills ~/.agents/skills
for s in hyperframes hyperframes-cli; do
  cp -R ai-skills-hub/skills/$s ~/.claude/skills/    # Claude Code
  cp -R ai-skills-hub/skills/$s ~/.agents/skills/    # Codex
done
```

윈도우(PowerShell):

```powershell
New-Item -ItemType Directory -Force "$env:USERPROFILE\.claude\skills", "$env:USERPROFILE\.agents\skills" | Out-Null
foreach ($s in "hyperframes", "hyperframes-cli") {
  Copy-Item -Recurse "ai-skills-hub\skills\$s" "$env:USERPROFILE\.claude\skills\"   # Claude Code
  Copy-Item -Recurse "ai-skills-hub\skills\$s" "$env:USERPROFILE\.agents\skills\"   # Codex
}
```

### 쓰는 법

영상을 만들 빈 폴더(프로젝트 폴더)에서 AI를 열고 부탁한다.

| | 영상 만들기 | 명령 직접 다루기 |
|---|---|---|
| Claude Code | `/hyperframes 만들 영상` | `/hyperframes-cli 할 일` |
| OpenAI Codex | `$hyperframes 만들 영상` | `$hyperframes-cli 할 일` |

"영상 만들어 줘", "렌더해 줘"처럼 말해도 저절로 쓴다.

```text
/hyperframes 「님의 침묵」을 소개하는 15초짜리 세로(9:16) 영상을 만들어 줘. 제목, 핵심 구절 세 개, 마무리 문구 순서로.
$hyperframes-cli 지금 프로젝트를 최종 품질로 out.mp4에 렌더해 줘.
```

흐름:

1. AI가 HTML 장면을 쓰고 `lint`·`check`로 오류를 고친 뒤, 장면 사진(`snapshot`)을 찍어 직접 확인한다.
2. `preview`로 브라우저 미리보기(Studio) 주소를 알려 준다. 거기서 보고 고칠 점을 말한다.
3. 됐다고 하면 `render`로 MP4를 만든다.

알아 둘 점:

- 처음에 "HyperFrames에 사용 기록을 보내겠다"고 한 번 묻는다. 싫으면 "아니"라고 하면 된다. 아예 끄려면 `npx hyperframes telemetry disable`(맥·윈도우 같음).
- 클라우드 렌더, HeyGen 아바타·음성 같은 기능은 HeyGen 계정이나 유료 요금제가 필요하다. 기본 렌더는 내 컴퓨터에서 무료로 된다.
- 원본에는 짝 스킬이 더 있다(`media-use`·`hyperframes-registry`·`slideshow` 등). 여기엔 기본 둘만 넣었다. AI가 그 이름을 대면 필요할 때 이 저장소에 추가해 달라고 하면 된다.

### 제거

먼저 HyperFrames가 내려받은 영상용 크롬을 지운다(맥·윈도우 같음).

```bash
npx hyperframes browser clear
```

맥:

```bash
for s in hyperframes hyperframes-cli; do
  rm -rf ~/.claude/skills/$s ~/.agents/skills/$s
done
```

윈도우(PowerShell):

```powershell
foreach ($s in "hyperframes", "hyperframes-cli") {
  Remove-Item -Recurse -Force "$env:USERPROFILE\.claude\skills\$s", "$env:USERPROFILE\.agents\skills\$s" -ErrorAction SilentlyContinue
}
```

- 만든 영상 프로젝트 폴더(안의 `.hyperframes` 포함)는 내 작업물이라 지우지 않는다.
- FFmpeg·Node.js는 다른 데서도 쓸 수 있어 남겨 둔다. 지우려면 맥은 `brew uninstall ffmpeg`, 윈도우는 `winget uninstall Gyan.FFmpeg`.

출처: [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes)의 `skills/hyperframes-cli`와 `skills/hyperframes`(Apache-2.0, 글꼴은 각자의 OFL). 바뀐 점은 [hyperframes-cli/NOTICE.txt](skills/hyperframes-cli/NOTICE.txt), [hyperframes/NOTICE.txt](skills/hyperframes/NOTICE.txt).

## 코드 정리 스킬 사용법 (code-simplifier·deslop·code-simplification)

AI가 코드를 고친 뒤 남기는 군더더기(뻔한 주석, 쓸데없는 try/catch·null 검사, 억지 타입 변환, 한 번만 쓰는 감싸기 함수, 깊은 if 중첩)를 걷어내고 읽기 쉽게 다듬는 세 스킬이다. 셋 다 **동작은 바꾸지 않는 것**이 원칙이고, **이름을 대고 직접 부를 때만** 쓴다. 준비물은 따로 없다(git은 있어야 한다).

| 스킬 | 하는 일 | 범위 | 언제 |
|---|---|---|---|
| code-simplifier | 중첩을 일찍 빠져나가기(early return)로 펴고, 이름을 다듬고, 쓸데없는 추상화·뻔한 주석을 지운다 | 이번 세션에서 고친 코드 | 기능을 다 만든 직후, 모양을 한 번 다듬을 때 |
| deslop | 군더더기만 콕 집어 지운다: 사람이 안 쓸 주석, 그 자리에 어울리지 않는 방어 코드, `any`로 억지 변환, 파이썬 함수 안 import | git 변경분 | 커밋·PR 직전에 AI 흔적만 걷어낼 때 |
| code-simplification | 지우기 전에 "왜 있는지"를 git 기록·호출부로 먼저 확인하고, 한 번에 하나씩 고치며 그때마다 테스트를 돌린다 | 지정한 코드(기본은 최근 고친 곳) | 얽힌 기존 코드를 안전하게 정리할 때 |

### 설치

동기화 스크립트를 쓰는 기기는 다음 실행 때 저절로 깔린다. 기본 스킬이라 따로 켤 필요가 없다.

윈도우(PowerShell):

```powershell
powershell -ExecutionPolicy Bypass -File "$env:USERPROFILE\GitHub\ai-skills-hub\scripts\sync.ps1"
```

맥(터미널):

```bash
bash ~/GitHub/ai-skills-hub/scripts/sync.sh
```

스크립트 없이 손으로 넣을 때는 저장소를 내려받은 폴더(`git clone https://github.com/korehan777/ai-skills-hub.git`을 실행한 곳)에서:

윈도우(PowerShell):

```powershell
New-Item -ItemType Directory -Force "$env:USERPROFILE\.claude\skills", "$env:USERPROFILE\.agents\skills" | Out-Null
foreach ($s in "code-simplifier", "deslop", "code-simplification") {
  Copy-Item -Recurse "ai-skills-hub\skills\$s" "$env:USERPROFILE\.claude\skills\"   # Claude Code
  Copy-Item -Recurse "ai-skills-hub\skills\$s" "$env:USERPROFILE\.agents\skills\"   # Codex
}
```

맥(터미널):

```bash
mkdir -p ~/.claude/skills ~/.agents/skills
for s in code-simplifier deslop code-simplification; do
  cp -R ai-skills-hub/skills/$s ~/.claude/skills/    # Claude Code
  cp -R ai-skills-hub/skills/$s ~/.agents/skills/    # Codex
done
```

새 세션부터 잡힌다. Claude Code는 `/`를 쳤을 때 나오는 목록에, Codex는 `/skills` 목록에 이름이 뜨면 된 것이다.

### 쓰는 법

코드를 고칠 폴더(저장소)에서 Claude Code나 Codex를 열고 부른다.

| | 부르는 법 |
|---|---|
| Claude Code | `/code-simplifier`, `/deslop`, `/code-simplification` 뒤에 할 일 |
| OpenAI Codex | `$code-simplifier`, `$deslop`, `$code-simplification` 뒤에 할 일 (또는 `/skills`에서 고르기) |

**셋 다 직접 부를 때만 쓴다.** "코드 정리해 줘"처럼 이름 없이 말하면 이 스킬들은 잡히지 않고 AI가 평소대로 처리한다. 셋이 하는 일이 겹쳐서, AI가 아무거나 골라 쓰거나 여럿을 섞어 쓰지 않도록 일부러 막아 두었다. 쓰려면 반드시 이름을 대고 부른다.

```text
/code-simplifier 방금 만든 HWPX 빌더 함수들 읽기 쉽게 다듬어 줘. 동작은 바꾸지 말고.
/deslop 커밋하기 전에 이번에 고친 파일에서 AI가 남긴 군더더기만 걷어내 줘.
/code-simplification scripts/rename.py의 파일명 검사 부분이 너무 얽혀 있어. 테스트 돌려 가며 하나씩 단순하게 바꿔 줘.
```

권하는 순서: 기능 구현 → `code-simplifier`(모양 다듬기) → `deslop`(커밋 직전 찌꺼기 청소) → `verification-before-completion`(검사 실행 후 완료 보고). 오래된 코드를 손볼 때는 `code-simplification`.

**한 번에 하나만 부른다.** 스킬은 AI가 읽는 지침서라서, 둘 이상을 한꺼번에 부르면 범위(변경분만 / 최근 코드만 / 지정한 곳)와 진행 방식(하나씩 테스트 / 한꺼번에 다듬기)이 섞여 결과를 예측하기 어렵다. 위 순서처럼 단계마다 하나씩 부른다.

바이브 코딩으로 여러 세션에 걸쳐 엉키고 중복이 쌓인 코드라면 `code-simplification`부터 쓴다. 나머지 둘은 최근 변경분만 보기 때문에 이미 커밋된 찌꺼기에는 손이 닿지 않는다. 시작 전에 지금 상태를 커밋해 두고, 가장 엉킨 파일 하나부터 맡긴다.

```text
/code-simplification scripts/rename.py가 여러 번 고치면서 중복과 죽은 코드가 쌓였어.
먼저 지금 동작을 확인할 테스트를 만들고, 한 번에 하나씩 정리해 줘. 기능은 바꾸지 마.
```

### 스킬별로 알아 둘 점

**code-simplifier**
- 원본은 앤트로픽이 Claude Code 팀에서 쓰던 정리 에이전트이고, Sentry가 이것을 Codex에서도 쓰는 스킬 형식으로 옮겼다.
- 본문의 "프로젝트 규칙" 항목(ES 모듈, `function` 키워드, React 규칙 등)은 앤트로픽 자기 프로젝트의 예시다. 실제로는 그 프로젝트의 `CLAUDE.md`·`AGENTS.md`가 우선한다. 파이썬 프로젝트라면 그 파일에 파이썬 규칙을 적어 두면 그대로 따른다.
- 기본으로 "이번 세션에서 고친 코드"만 건드린다. 더 넓게 하려면 파일이나 폴더를 대 준다.

**deslop**
- 기준 브랜치(main 또는 master)와 지금 브랜치의 차이에서 찾는다. GitHub CLI(`gh`)가 있으면 그것으로 기준 브랜치를 알아내고, 없으면 git만으로 찾는다. 윈도우에 `gh`를 따로 깔지 않아도 된다.
- main에 바로 커밋하며 작업한다면 브랜치 차이가 없으므로, 아직 커밋하지 않은 변경(`git diff HEAD`)을 대상으로 한다. 그래서 **커밋하기 전에** 부르는 것이 가장 잘 맞는다. 이미 커밋했다면 "최근 커밋 3개를 대상으로"처럼 범위를 말해 준다.
- 끝나면 무엇을 지웠는지 1~3문장으로만 보고한다.

**code-simplification**
- 테스트가 있는 프로젝트에서 힘을 낸다. 테스트가 없으면 고치기 전에 "테스트부터 만들지" 묻거나 손으로 확인할 방법을 정한다.
- 정리만 하고 기능 추가는 섞지 않는다(정리 커밋과 기능 커밋을 나눈다).
- 줄 수를 줄이는 것이 목표가 아니다. "처음 보는 사람이 더 빨리 이해하는가"가 기준이라, 오히려 줄이 늘 때도 있다.

### 제거

동기화 스크립트를 쓰는 기기는 제외 목록(`exclude.txt`)에 이름을 적고 스크립트를 다시 실행한다. 손으로 지울 때:

윈도우(PowerShell):

```powershell
foreach ($s in "code-simplifier", "deslop", "code-simplification") {
  Remove-Item -Recurse -Force "$env:USERPROFILE\.claude\skills\$s", "$env:USERPROFILE\.agents\skills\$s" -ErrorAction SilentlyContinue
}
```

맥(터미널):

```bash
for s in code-simplifier deslop code-simplification; do
  rm -rf ~/.claude/skills/$s ~/.agents/skills/$s
done
```

앤트로픽 공식 플러그인 `code-simplifier@claude-plugins-official`을 따로 설치했다면 같은 이름이 두 번 잡히니 하나만 남긴다(`/plugin uninstall code-simplifier@claude-plugins-official`).

### 출처

- 세 스킬 공통: 직접 부를 때만 쓰도록 설정 두 줄을 바꿨다(`SKILL.md`에 `disable-model-invocation: true`, `agents/openai.yaml`에 `allow_implicit_invocation: false`). 저절로 쓰이게 되돌리려면 이 두 줄을 지우거나 `true`로 바꾼다.
- code-simplifier: [getsentry/skills](https://github.com/getsentry/skills)의 `skills/code-simplifier`(Apache-2.0). 앤트로픽의 [code-simplifier 에이전트](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/code-simplifier)를 바탕으로 한 것이다. 본문은 그대로다. [NOTICE.txt](skills/code-simplifier/NOTICE.txt)
- deslop: [getsentry/skills](https://github.com/getsentry/skills)에 있던 `deslop`(Apache-2.0). Sentry는 2026년 1월 이 스킬을 빼고 code-simplifier로 바꿨으므로, 빠지기 직전 판을 가져왔다. 원본은 더 이상 관리되지 않는다. 기준 브랜치 찾기(`gh` 없이도)와 main에서 바로 작업할 때의 범위를 고쳤다. [NOTICE.txt](skills/deslop/NOTICE.txt)
- code-simplification: [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills)의 `skills/code-simplification`(MIT). 본문은 그대로다. [NOTICE.txt](skills/code-simplification/NOTICE.txt)

## 성능 스킬 사용법 (performance-optimization·observability-and-instrumentation)

서버나 프로그램이 느릴 때 쓰는 두 스킬이다. 둘 다 [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills)(MIT)에 있는 것으로, `code-simplification`과 같은 저장소다. 원칙은 하나다. **재 보기 전에는 고치지 않는다.** "빨라졌다"는 AI의 말이 아니라 전후 숫자로 판단한다. 코드를 직접 읽지 못해도 결과를 판단할 수 있는 까닭이다.

| 스킬 | 하는 일 | 언제 |
|---|---|---|
| observability-and-instrumentation | 운영 중인 서비스에 기록(로그)·수치(응답 시간, 오류 수 등)·경보를 심어 실제 동작이 보이게 한다. 비밀값·개인정보는 기록하지 않는다는 규칙이 들어 있다 | **어디가 느린지 아무도 모를 때**, 운영 중 문제가 생겼는데 남은 기록으로는 원인을 알 수 없을 때 |
| performance-optimization | ① 측정 → ② 병목 찾기 → ③ 그곳만 고치기 → ④ 다시 재서 남길지 되돌릴지 → ⑤ 다시 느려지지 않게 검사 남기기. 서버 쪽은 N+1 조회(행마다 DB를 따로 부름), 색인을 타지 않는 조회, DB 연결 부족, 캐시 오용을 짚는다 | **느린 곳을 잴 수 있을 때**. 특정 기능·페이지가 느리다는 증상이 있을 때 |

순서: 잴 수단이 없으면 `observability-and-instrumentation`으로 먼저 보이게 하고, 그다음 `performance-optimization`으로 고친다. 둘 다 **직접 부를 때만** 쓴다. 운영 서버에서 예상치 못한 성능 변경·기록 추가가 일어나지 않게 하려는 것이다.

준비물은 따로 없다. 측정에 필요한 도구(파이썬이면 cProfile 같은 기본 도구)는 AI가 그때 고르거나 설치한다.

### 설치

동기화 스크립트를 쓰는 기기는 다음 실행 때 저절로 깔린다. 기본 스킬이라 따로 켤 필요가 없다.

윈도우(PowerShell):

```powershell
powershell -ExecutionPolicy Bypass -File "$env:USERPROFILE\GitHub\ai-skills-hub\scripts\sync.ps1"
```

맥(터미널):

```bash
bash ~/GitHub/ai-skills-hub/scripts/sync.sh
```

스크립트 없이 손으로 넣을 때는 저장소를 내려받은 폴더에서:

윈도우(PowerShell):

```powershell
New-Item -ItemType Directory -Force "$env:USERPROFILE\.claude\skills", "$env:USERPROFILE\.agents\skills" | Out-Null
foreach ($s in "performance-optimization", "observability-and-instrumentation") {
  Copy-Item -Recurse "ai-skills-hub\skills\$s" "$env:USERPROFILE\.claude\skills\"   # Claude Code
  Copy-Item -Recurse "ai-skills-hub\skills\$s" "$env:USERPROFILE\.agents\skills\"   # Codex
}
```

맥(터미널):

```bash
mkdir -p ~/.claude/skills ~/.agents/skills
for s in performance-optimization observability-and-instrumentation; do
  cp -R ai-skills-hub/skills/$s ~/.claude/skills/    # Claude Code
  cp -R ai-skills-hub/skills/$s ~/.agents/skills/    # Codex
done
```

**서버에서 쓰려면** 서버에도 있어야 한다. 내 PC에 깔린 스킬은 서버로 따라가지 않는다.
- 서버에 접속해 작업한다면, 서버 터미널에서 허브를 받아 `sync.sh`를 실행한다(맥과 같은 방법).
- Codex 클라우드 작업이라면, 프로젝트 저장소 안 `.agents/skills/`(Codex)와 `.claude/skills/`(Claude Code)에 두 폴더를 복사해 커밋한다. 클라우드 작업 공간에는 내 사용자 폴더가 없어서 저장소 안에 있는 스킬만 보인다.

새 세션부터 잡힌다. Claude Code는 `/`를 쳤을 때 나오는 목록에, Codex는 `/skills` 목록에 이름이 뜨면 된 것이다.

### 쓰는 법

| | 부르는 법 |
|---|---|
| Claude Code | `/performance-optimization`, `/observability-and-instrumentation` 뒤에 할 일 |
| OpenAI Codex | `$performance-optimization`, `$observability-and-instrumentation` 뒤에 할 일 (또는 `/skills`에서 고르기) |

"느려", "빠르게 해 줘"처럼 이름 없이 말하면 이 스킬들은 잡히지 않는다. 반드시 이름을 대고 부른다.

**느린 곳이 정해져 있을 때**

```text
$performance-optimization

[증상] [어떤 기능·페이지]가 느려. (예: 목록 페이지가 열리는 데 5초 넘게 걸림)
[측정] 고치기 전에 지금 속도를 파이썬 도구(cProfile 등)로 재서 숫자로 보여 줘.
  운영 서비스에 부하를 주지 말고, 테스트 데이터나 별도 환경에서 재.
[범위] 측정으로 가장 오래 걸린다고 나온 곳 한 군데만 고쳐.
[판단] 고친 뒤 같은 방법으로 다시 재서 전후 숫자를 표로 보여 줘.
  빨라지지 않았으면 되돌려. 기존 테스트가 모두 통과해야 남겨.
[보고] 무엇이 느렸는지, 왜 느렸는지, 무엇을 바꿨는지 코드를 모르는 사람도 알게 설명해.
```

**어디가 느린지 모를 때 (먼저 보이게 하기)**

```text
$observability-and-instrumentation

이 서비스가 가끔 느려지는데 어디서 느린지 알 수 없어.
1. 먼저 "정상"의 기준을 정해 줘(예: 주요 기능별 응답 시간, 오류 비율).
2. 그 기준을 잴 수 있도록 가장 중요한 기능 몇 곳에만 응답 시간과 오류를 기록하게 해 줘.
   비밀값, 비밀번호, 개인정보, 요청 본문 전체는 절대 기록하지 마.
3. 기록이 어디에 쌓이는지, 내가 어떻게 보면 되는지 쉬운 말로 알려 줘.
4. 기능은 바꾸지 마. 작업 브랜치에서 하고, 운영 서비스 재시작은 내가 직접 할게.
```

며칠 기록을 모은 뒤, 그 기록에서 가장 느린 곳을 `performance-optimization`에 넘긴다.

### 알아 둘 점

- **한 번에 하나만 바꾼다.** 여러 곳을 동시에 바꾸면 어느 것이 효과였는지 알 수 없다. 이 스킬도 "Step 2에서 찾은 한 곳만 고치라"고 한다.
- **운영 서버에 부하 시험을 하지 않는다.** 측정은 테스트 환경이나 사용자가 적은 시간에 한다.
- **빨라져도 동작이 같은지** 기존 테스트로 확인한다. 빨라졌지만 결과가 달라졌다면 되돌린다.
- **되돌린 시도도 기록하게 한다.** 무엇이 효과가 없었는지 남아 있어야 같은 시도를 반복하지 않는다.
- 캐시는 조심한다. 이 스킬은 "사용자마다 다른 내용을 캐시 열쇠에 빠뜨리면 남의 데이터가 보인다", "꼭 최신이어야 하는 값(잔액·권한 등)은 캐시하지 말라"고 경고한다. AI가 캐시를 넣자고 하면 이 두 가지를 확인했는지 묻는다.
- 본문의 예시는 자바스크립트 위주다(`console.time`, Lighthouse 등). 원칙은 파이썬 서버에도 그대로 맞으니, 프롬프트에 "파이썬 도구로"라고 밝혀 준다.
- 본문이 가리키는 `debugging-and-error-recovery`, `shipping-and-launch`, `security-and-hardening`은 이 저장소에 없다. "그 일은 그 스킬로" 하는 안내일 뿐이라 없어도 동작한다. 지금 일어난 고장의 원인 찾기는 이 저장소의 `diagnosing-bugs`가 맡는다.

### 제거

동기화 스크립트를 쓰는 기기는 제외 목록(`exclude.txt`)에 이름을 적고 스크립트를 다시 실행한다. 손으로 지울 때:

윈도우(PowerShell):

```powershell
foreach ($s in "performance-optimization", "observability-and-instrumentation") {
  Remove-Item -Recurse -Force "$env:USERPROFILE\.claude\skills\$s", "$env:USERPROFILE\.agents\skills\$s" -ErrorAction SilentlyContinue
}
```

맥(터미널):

```bash
for s in performance-optimization observability-and-instrumentation; do
  rm -rf ~/.claude/skills/$s ~/.agents/skills/$s
done
```

### 출처

[addyosmani/agent-skills](https://github.com/addyosmani/agent-skills)(MIT, 커밋 57d90c8, 2026-12-02)의 `skills/performance-optimization`, `skills/observability-and-instrumentation`. 본문과 `references/` 참고 파일은 그대로 두었고, 직접 부를 때만 쓰도록 설정 두 줄을 바꿨다(`SKILL.md`에 `disable-model-invocation: true`, `agents/openai.yaml`에 `allow_implicit_invocation: false`). [performance-optimization NOTICE.txt](skills/performance-optimization/NOTICE.txt), [observability-and-instrumentation NOTICE.txt](skills/observability-and-instrumentation/NOTICE.txt)

## regression-guard 사용법 (회귀 지킴이)

어제까지 되던 기능이 오늘 깨졌을 때 쓰는 스킬이다. 이 저장소에서 직접 만들었다. 회귀를 다루는 기존 스킬(`diagnosing-bugs`, `tdd`, `verification-before-completion`)의 핵심을 "어제는 됐다"는 상황에 맞춰 한 순서로 묶었다. 코드를 직접 읽지 못해도 판단할 수 있게 쉬운 말로 보고한다.

| 단계 | 하는 일 |
|---|---|
| 0. 안전 | 원인을 밝히기 전에는 아무것도 고치지 않는다. 고칠 때는 작업 브랜치에서. 실제 DB·외부 API·비밀값은 쓰지도 출력하지도 않는다 |
| 1. 증상 고정 | 오류를 그대로 적고, 증상을 다시 볼 수 있는 가장 짧은 방법과 "마지막 정상 시점"을 정한다 |
| 2. 회귀인가 변경 유실인가 | 어제 고친 커밋이 지금 코드에 살아 있는지 본다. 사라졌으면 회귀가 아니라 **변경 유실**이다. 찾아서 복구 방법을 제안하고 멈춘다 |
| 3. 코드인가 바깥인가 | 마지막 정상 커밋을 별도 폴더에 꺼내 돌려 본다. 되면 코드 탓 → 커밋을 반씩 나눠 범인을 찾는다(`git bisect`). 안 되면 패키지·설정·데이터·외부 서비스·디스크를 비교한다 |
| 4. 회귀 테스트 먼저 | 고치기 전에 증상을 재현하는 테스트를 만들고 실패를 확인한다 |
| 5. 고치기 | 원인만 최소로 고친다. 고친 것을 잠깐 되돌리면 테스트가 실패하고, 복원하면 통과하는지까지 본다 |
| 6. 다시 오지 않게 | 테스트를 남기고, `docs/REGRESSIONS.md`에 기록하고, 테스트 자동 실행(GitHub Actions)이 없으면 설정을 제안한다 |
| 7. 보고 | 무엇이 깨졌나 / 왜 / 무엇을 고쳤나 / 다시 안 오게 한 장치 / 사람이 할 일을 표로 |

**직접 부를 때만** 쓴다. "고장 났어"처럼 말하면 저절로 잡히는 `diagnosing-bugs`와 섞이지 않게 하려는 것이다. 둘의 차이: `diagnosing-bugs`는 원인 모를 버그 일반을 다루고, `regression-guard`는 "어제는 됐다"는 단서를 이용해 정상 버전과 비교하는 데서 시작한다.

### 설치

동기화 스크립트를 쓰는 기기는 다음 실행 때 저절로 깔린다. 기본 스킬이라 따로 켤 필요가 없다.

윈도우(PowerShell):

```powershell
powershell -ExecutionPolicy Bypass -File "$env:USERPROFILE\GitHub\ai-skills-hub\scripts\sync.ps1"
```

맥(터미널):

```bash
bash ~/GitHub/ai-skills-hub/scripts/sync.sh
```

스크립트 없이 손으로 넣을 때는 저장소를 내려받은 폴더에서:

윈도우(PowerShell):

```powershell
New-Item -ItemType Directory -Force "$env:USERPROFILE\.claude\skills", "$env:USERPROFILE\.agents\skills" | Out-Null
Copy-Item -Recurse "ai-skills-hub\skills\regression-guard" "$env:USERPROFILE\.claude\skills\"   # Claude Code
Copy-Item -Recurse "ai-skills-hub\skills\regression-guard" "$env:USERPROFILE\.agents\skills\"   # Codex
```

맥(터미널):

```bash
mkdir -p ~/.claude/skills ~/.agents/skills
cp -R ai-skills-hub/skills/regression-guard ~/.claude/skills/    # Claude Code
cp -R ai-skills-hub/skills/regression-guard ~/.agents/skills/    # Codex
```

**서버에서 쓰려면** 서버에도 있어야 한다. 서버에 접속해 작업한다면 서버 터미널에서 허브를 받아 `sync.sh`를 실행한다. Codex 클라우드 작업이라면 프로젝트 저장소 안 `.agents/skills/`와 `.claude/skills/`에 이 폴더를 복사해 커밋한다.

새 세션부터 잡힌다. Claude Code는 `/`를 쳤을 때 나오는 목록에, Codex는 `/skills` 목록에 이름이 뜨면 된 것이다.

### 쓰는 법

| | 부르는 법 |
|---|---|
| Claude Code | `/regression-guard` 뒤에 증상 |
| OpenAI Codex | `$regression-guard` 뒤에 증상 (또는 `/skills`에서 고르기) |

증상은 구체적일수록 빠르다. 무엇이 / 어떻게 이상한지 / 오류 메시지 그대로 / 언제까지 됐는지.

```text
/regression-guard
어제 저녁까지 잘 되던 [기능]이 오늘 아침부터 [증상]으로 동작해.
오류 메시지: [그대로 붙여 넣기]
어제 마지막으로 서버에 반영한 버전은 [버전 번호, 모르면 "모름"]이야.
```

끝나면 7단계 보고 표가 나온다. "사람이 할 일" 칸(작업 브랜치 합치기, 서비스 재시작, 키 갱신 등)만 직접 하면 된다.

### 알아 둘 점

- 2단계에서 **변경 유실**로 판정되면 거기서 멈춘다. 노트북과 데스크톱을 오가며 작업할 때 자주 생긴다. 막는 습관: 작업 시작 전 `git pull`, 기기를 바꾸기 전 커밋·푸시.
- 3단계에서 마지막 정상 버전을 **별도 폴더**(`git worktree`)에 꺼내 시험하므로 운영 폴더는 건드리지 않는다. 끝나면 그 폴더를 정리한다.
- 원인이 키 만료·외부 장애·사용량 한도처럼 **바깥 사정**이면 코드를 고치지 않고, 사람이 할 조치만 안내한다.
- 회귀 테스트를 걸 알맞은 자리가 없으면 억지로 걸지 않고 "구조상 묶을 수 없다"를 보고한다. 그 부분은 구조 개선이 필요하다는 신호다.
- 성능이 어제보다 느려진 경우에도 쓴다. 이때는 속도를 숫자로 재서 비교하고, 고치는 일은 원하면 `performance-optimization`으로 넘긴다.
- 6단계의 테스트 자동 실행 설정은 제안만 하고, 원한다고 답해야 만든다.

### 제거

동기화 스크립트를 쓰는 기기는 제외 목록(`exclude.txt`)에 `regression-guard`를 적고 스크립트를 다시 실행한다. 손으로 지울 때:

윈도우(PowerShell):

```powershell
Remove-Item -Recurse -Force "$env:USERPROFILE\.claude\skills\regression-guard", "$env:USERPROFILE\.agents\skills\regression-guard" -ErrorAction SilentlyContinue
```

맥(터미널):

```bash
rm -rf ~/.claude/skills/regression-guard ~/.agents/skills/regression-guard
```

프로젝트에 생긴 회귀 테스트와 `docs/REGRESSIONS.md`는 지우지 않는다. 그것이 회귀를 막는 장치다.

## superpowers 묶음 사용법 (선택)

[obra/superpowers](https://github.com/obra/superpowers)(Jesse Vincent, MIT)는 AI 코딩의 순서를 강제하는 스킬 묶음이다. 바로 코드를 짜지 않고 **질문으로 설계 다듬기 → 승인 → 작은 단계로 계획 → 테스트 먼저 구현(RED-GREEN-REFACTOR) → 리뷰 → 검사 후 마무리**를 거치게 한다. 이 저장소에는 superpowers v7.1.0의 15개 스킬이 모두 들어 있다.

- `verification-before-completion`은 기본 스킬이라 모든 기기에 이미 깔려 있다.
- 나머지 14개는 **선택 묶음**이다. 기본으로 꺼져 있고, 켠 기기에만 깔린다.

선택 묶음으로 둔 까닭: `using-superpowers`는 "대화를 시작할 때마다", `brainstorming`은 "무엇이든 새로 만들기 전에(소프트웨어 밖의 일도)" 먼저 끼어들도록 쓰여 있다. 모든 기기에 깔면 국어 교재·HWPX 작업처럼 코딩과 무관한 세션에서도 설계 질문부터 시작하게 된다. 코딩 프로젝트를 주로 하는 기기에서만 켜는 편이 낫다.

### 들어 있는 스킬

| 스킬 | 하는 일 |
|---|---|
| using-superpowers | 대화 시작 때 읽혀서 "조금이라도 맞는 스킬이 있으면 반드시 먼저 부르라"는 규칙을 세운다. 묶음 전체를 움직이는 입구 |
| brainstorming | 만들기 전에 질문으로 의도를 다듬고 설계를 보여 준다. **설계를 승인받기 전에는 코드를 쓰지 않는다.** 설계 문서는 `docs/superpowers/specs/`에 저장 |
| writing-plans | 승인된 설계를 따로 테스트·검토할 수 있는 작업들로 나누고, 작업마다 "테스트 쓰기→실패 확인→구현→통과 확인→커밋"처럼 확인 가능한 단계로 적은 구현 계획을 쓴다(`docs/superpowers/plans/`) |
| subagent-driven-development | 계획의 작업마다 하위 에이전트에게 구현을 맡기고, 작업마다 검토한다 |
| executing-plans | 하위 에이전트 없이 이 세션에서 직접 계획을 실행한다 |
| dispatching-parallel-agents | 서로 독립된 일을 여러 하위 에이전트에 동시에 맡긴다 |
| test-driven-development | 실패하는 테스트를 먼저 보고 나서 최소 구현, 그다음 정리(REFACTOR). "실패하는 테스트 없이 제품 코드 없음" |
| systematic-debugging | 고치기 전에 근본 원인부터 찾는 4단계 디버깅 |
| requesting-code-review | 큰 작업을 마친 뒤 리뷰어 에이전트에게 검토를 맡긴다 |
| receiving-code-review | 리뷰 의견을 무조건 따르지 않고 기술적으로 확인한 뒤 반영한다 |
| using-git-worktrees | 기능 작업을 git worktree로 분리된 작업 폴더에서 한다 |
| finishing-a-development-branch | 테스트를 확인한 뒤 병합·PR·보관·폐기 중 하나를 고르게 하고 정리한다 |
| writing-skills | 새 스킬을 만들고 고치고, 실제로 동작하는지 시험한다 |
| diagnosing-superpowers | superpowers 세션이 꼬였을 때(헛수고, 계획 무시, 비용 과다) 기록을 보고 원인을 진단한다 |
| verification-before-completion | (기본 스킬) 검사 명령을 실제로 돌려 보기 전엔 "다 됐다"고 말하지 않는다 |

### 켜기 (설치)

**동기화 스크립트를 쓰는 기기(권장)**: 그 기기의 켜기 목록에 `superpowers` 한 줄을 넣고 스크립트를 실행한다. 켜기 목록 파일은 스크립트를 한 번 실행하면 생기고, 아래 명령은 파일이 없어도 만들어 준다.

윈도우(PowerShell):

```powershell
New-Item -ItemType Directory -Force "$env:USERPROFILE\.ai-skills-hub" | Out-Null
Add-Content -Encoding utf8 "$env:USERPROFILE\.ai-skills-hub\include.txt" "superpowers"
powershell -ExecutionPolicy Bypass -File "$env:USERPROFILE\GitHub\ai-skills-hub\scripts\sync.ps1"
```

맥(터미널):

```bash
mkdir -p ~/.ai-skills-hub
echo superpowers >> ~/.ai-skills-hub/include.txt
bash ~/GitHub/ai-skills-hub/scripts/sync.sh
```

메모장(`notepad`)이나 텍스트편집기(`open -e`)로 `include.txt`를 열어 `# superpowers` 줄의 `#`을 지워도 된다. 출력에 `켠 선택(이 기기): superpowers`와 `설치  brainstorming` 같은 줄이 보이면 된 것이다.

**손으로 넣을 때**: 저장소를 내려받은 폴더에서 `optional.txt`에 적힌 14개와 기본 스킬 `verification-before-completion`을 함께 복사한다. 스킬끼리 서로 부르므로 일부만 넣으면 중간에 끊긴다.

윈도우(PowerShell):

```powershell
$names = @(Get-Content ai-skills-hub\optional.txt | Where-Object { $_ -match '^superpowers\s' } | ForEach-Object { ($_ -split '\s+')[1] }) + "verification-before-completion"
New-Item -ItemType Directory -Force "$env:USERPROFILE\.claude\skills", "$env:USERPROFILE\.agents\skills" | Out-Null
foreach ($s in $names) {
  Copy-Item -Recurse -Force "ai-skills-hub\skills\$s" "$env:USERPROFILE\.claude\skills\"   # Claude Code
  Copy-Item -Recurse -Force "ai-skills-hub\skills\$s" "$env:USERPROFILE\.agents\skills\"   # Codex
}
```

맥(터미널):

```bash
names="$(awk '$1=="superpowers"{print $2}' ai-skills-hub/optional.txt) verification-before-completion"
mkdir -p ~/.claude/skills ~/.agents/skills
for s in $names; do
  cp -R ai-skills-hub/skills/$s ~/.claude/skills/    # Claude Code
  cp -R ai-skills-hub/skills/$s ~/.agents/skills/    # Codex
done
```

새 세션부터 적용된다.

### 이 저장소판과 공식 플러그인 중 하나만

superpowers는 원래 플러그인으로도 나온다. **둘 중 하나만** 쓴다. 둘 다 깔면 같은 스킬이 두 번 잡힌다.

| | 이 저장소의 선택 묶음 | 공식 플러그인 |
|---|---|---|
| 설치 | 위 켜기 | Claude Code: `/plugin install superpowers@claude-plugins-official`<br>Codex: `/plugins`에서 `superpowers` 검색 → Install Plugin (Codex 앱은 왼쪽 Plugins) |
| 갱신 | 이 저장소에 새 판을 들여와야 바뀐다. 세 기기가 늘 같은 판 | 플러그인이 알아서 최신판을 받는다 |
| 시작 훅 | 없다. `using-superpowers`는 설명문을 보고 AI가 대화 시작 때 읽는다 | Claude Code는 세션 시작 때 `using-superpowers`를 반드시 넣어 준다(Codex 플러그인은 훅이 없어 이 저장소판과 같다) |
| 기기마다 끄고 켜기 | `include.txt`·`exclude.txt`로 | 기기마다 플러그인을 설치·제거 |

Claude Code에서 묶음이 덜 지켜진다 싶으면(설계 질문 없이 바로 코드를 짠다 등) 그 기기에서만 이 저장소판을 끄고 공식 플러그인을 쓴다.

### 쓰는 법

켜 두면 거의 저절로 돈다. 코딩 프로젝트 폴더에서 Claude Code나 Codex를 열고 만들 것을 말하면 된다.

```text
카페 등급 점검 결과를 월별로 비교하는 기능을 만들고 싶어.
```

1. **brainstorming**이 먼저 질문한다(한 번에 하나씩). 답하다 보면 설계 요약이 나오고, "좋다"고 해야 다음으로 간다.
2. **writing-plans**가 작업 단위로 나눈 계획 문서를 만든다. 읽어 보고 승인한다.
3. **subagent-driven-development**(Claude Code·Codex처럼 하위 에이전트가 되는 곳) 또는 **executing-plans**로 작업마다 **test-driven-development**를 지키며 구현한다.
4. 작업마다 리뷰가 돌고, 끝나면 **verification-before-completion**으로 검사한 뒤 **finishing-a-development-branch**가 병합·PR 여부를 묻는다.

직접 부를 수도 있다.

| | 부르는 법 |
|---|---|
| Claude Code | `/brainstorming 만들 것`, `/systematic-debugging 증상` 등 |
| OpenAI Codex | `$brainstorming 만들 것`, `$systematic-debugging 증상` 등 (또는 `/skills`에서 고르기) |

알아 둘 점:

- **절차를 건너뛰고 싶을 때는 말로 한다.** "질문 없이 바로 고쳐 줘", "계획 문서는 만들지 마"라고 하면 따른다. 사용자의 지시와 `CLAUDE.md`·`AGENTS.md`가 스킬보다 우선한다.
- 작은 일에는 무겁다. 한 줄 고치기에도 설계 질문이 붙을 수 있다. 그런 프로젝트가 많은 기기라면 켜지 않는다.
- 이미 있는 비슷한 스킬과 겹친다: `test-driven-development` ↔ `tdd`, `systematic-debugging` ↔ `diagnosing-bugs`. 둘 다 깔려 있으면 AI가 아무거나 고를 수 있다. 하나로 정하려면 안 쓸 쪽을 그 기기의 `exclude.txt`에 적는다(보기는 위 [선택 묶음 켜기](#선택-묶음-켜기-includetxt)).
- 스킬 안에 `superpowers:writing-plans`처럼 적힌 이름은 플러그인식 표기다. 이 저장소에서는 같은 이름의 스킬(`writing-plans`)을 가리킨다.
- 설계·계획 문서는 프로젝트 안의 `docs/superpowers/`에 쌓인다. 저장소에 남기기 싫으면 `.gitignore`에 넣거나 "문서는 커밋하지 마"라고 한다.
- `using-git-worktrees`·`finishing-a-development-branch`는 git 작업 폴더를 따로 만들고 병합까지 다룬다. 노트북과 데스크톱을 오가며 같은 저장소를 쓴다면, 기기를 바꾸기 전에 그 작업 폴더의 변경을 커밋·푸시했는지 확인한다.

### 끄기 (제거)

**동기화 스크립트를 쓰는 기기**: 켜기 목록에서 `superpowers` 줄을 지우거나 앞에 `#`을 붙이고 스크립트를 다시 실행한다. 14개가 그 기기의 두 스킬 폴더에서 지워진다(`verification-before-completion`은 기본 스킬이라 남는다).

윈도우(PowerShell):

```powershell
notepad "$env:USERPROFILE\.ai-skills-hub\include.txt"     # superpowers 줄을 지우고 저장
powershell -ExecutionPolicy Bypass -File "$env:USERPROFILE\GitHub\ai-skills-hub\scripts\sync.ps1"
```

맥(터미널):

```bash
sed -i '' 's/^superpowers$/# superpowers/' ~/.ai-skills-hub/include.txt
bash ~/GitHub/ai-skills-hub/scripts/sync.sh
```

**손으로 넣었을 때**: 저장소를 내려받은 폴더에서

윈도우(PowerShell):

```powershell
$names = @(Get-Content ai-skills-hub\optional.txt | Where-Object { $_ -match '^superpowers\s' } | ForEach-Object { ($_ -split '\s+')[1] })
foreach ($s in $names) {
  Remove-Item -Recurse -Force "$env:USERPROFILE\.claude\skills\$s", "$env:USERPROFILE\.agents\skills\$s" -ErrorAction SilentlyContinue
}
```

맥(터미널):

```bash
for s in $(awk '$1=="superpowers"{print $2}' ai-skills-hub/optional.txt); do
  rm -rf ~/.claude/skills/$s ~/.agents/skills/$s
done
```

프로젝트에 생긴 `docs/superpowers/` 문서는 내 작업물이라 지우지 않는다. 필요 없으면 직접 지운다.

### 출처

[obra/superpowers](https://github.com/obra/superpowers) v7.1.0(커밋 522986d, 2026-12-11)의 `skills/` 15개(MIT). 스킬 파일은 그대로 두었고, 각 폴더에 Codex용 `agents/openai.yaml`(한국어 설명), `LICENSE.txt`, `NOTICE.txt`를 더했다. 플러그인의 시작 훅(hooks)과 다른 프로그램용 설정은 넣지 않았다. 새 판이 나오면 "superpowers를 최신판으로 갱신해 줘"라고 하면 된다.

## Orca 묶음 안내 (선택, 저장만)

[stablyai/orca](https://github.com/stablyai/orca)(MIT)의 `skills/` 폴더에 있는 스킬 11개를 **저장만** 해 두었다. 두 선택 묶음(`orca`, `orca-legacy`)이라 동기화 스크립트를 실행해도 **어느 기기에도 깔리지 않는다.** 그 기기의 `include.txt`에 묶음 이름을 적어야 깔린다.

### Orca가 무엇인가

Orca는 스킬이 아니라 **데스크톱 앱**이다(맥·윈도우·리눅스, 휴대폰 동반 앱 있음). Claude Code, Codex 같은 코딩 에이전트 여러 개를 한 화면에서 동시에 돌리되, 각각을 서로 분리된 git worktree에서 돌린다. 각 에이전트는 내 요금제로 쓴다.

- 같은 프롬프트를 여러 에이전트에 맡기고 결과를 비교해 나은 것을 합친다.
- SSH로 다른 컴퓨터(예: 맥미니)에서 에이전트를 돌린다.
- Claude·Codex 사용량과 한도 초기화 시각을 보고, 계정을 바꾼다.
- 휴대폰으로 진행 상황을 보고 지시한다.

여기 저장한 스킬들은 **그 앱을 AI가 조작하게 하는 리모컨**이다. 스킬 본문은 사용 설명서가 아니라, 설치된 Orca 실행 파일에서 그 버전에 맞는 안내를 불러오는 짧은 연결 파일이다. 그래서 **Orca 앱이 없으면 깔아도 쓸모가 없다.**

### 들어 있는 스킬

**`orca` 묶음 (현재 이름, 9개)**

| 스킬 | 하는 일 |
|---|---|
| orca-cli | `orca` 명령으로 Orca의 worktree·터미널·저장소·내장 브라우저를 조작한다. "다른 에이전트에게 넘겨"처럼 일을 넘길 때도 쓴다 |
| orchestration | 일을 Orca 일꾼 에이전트 여러 개에 나눠 맡기고, 결과를 거두고, 감독한다(작업 순서, 질문·답, 결정 대기) |
| orca-computer-use | `orca computer`로 다른 앱 창을 뒤에서 조작한다(클릭·입력·메뉴·화면 캡처). 명령으로 할 수 없을 때만 |
| orca-emulator | 맥에서 iOS 시뮬레이터를 Orca 안에서 조작한다 |
| orca-emulator-android | 안드로이드 기기·에뮬레이터를 adb로 Orca 안에서 조작한다 |
| orca-jira | Orca에 연결한 Jira 이슈를 읽고, 상태를 바꾸고, 완료 댓글을 단다 |
| orca-linear | Orca에 연결한 Linear 티켓을 읽고, 상태를 바꾸고, 완료 댓글을 단다 |
| orca-per-workspace-env | 작업 공간마다 새로 만드는 실행 환경(클라우드 샌드박스, VM, SSH 호스트, 로컬 컨테이너)을 설정·점검한다 |
| orca-plugin-authoring | Orca 플러그인(테마, 패널, 명령, 편집기 등)을 만들고 고치고 배포한다 |

**`orca-legacy` 묶음 (옛 이름, 2개)**

| 스킬 | 무엇인가 |
|---|---|
| linear-tickets | `orca-linear`의 옛 이름 |
| jira-tickets | `orca-jira`의 옛 이름 |

원본에서 예전 설치와 맞추려고 남겨 둔 것이다. `orca`와 함께 켜면 같은 스킬이 두 번 잡히므로 따로 묶어 두었다. 보통은 켤 일이 없다.

### 나중에 쓰고 싶어지면 (켜기)

1. 그 기기에 Orca 앱을 먼저 설치한다: https://onorca.dev/download (맥은 `brew install --cask stablyai/orca/orca`로도 된다)
2. 그 기기의 켜기 목록에 `orca`를 적고 동기화 스크립트를 실행한다.

윈도우(PowerShell):

```powershell
New-Item -ItemType Directory -Force "$env:USERPROFILE\.ai-skills-hub" | Out-Null
Add-Content -Encoding utf8 "$env:USERPROFILE\.ai-skills-hub\include.txt" "orca"
powershell -ExecutionPolicy Bypass -File "$env:USERPROFILE\GitHub\ai-skills-hub\scripts\sync.ps1"
```

맥(터미널):

```bash
mkdir -p ~/.ai-skills-hub
echo orca >> ~/.ai-skills-hub/include.txt
bash ~/GitHub/ai-skills-hub/scripts/sync.sh
```

필요한 스킬만 켜려면 묶음 이름 대신 스킬 이름(예: `orca-cli`, `orchestration`)을 한 줄씩 적는다.

> **다른 경로로 이미 깔았다면 켜지 않는다.** `npx skills add stablyai/orca ...` 같은 명령이나 Orca 앱 쪽 안내로 Orca 스킬을 이미 깔았다면, 여기 묶음은 켜지 않는다. 같은 스킬이 두 번 잡힌다. 스킬 본문은 설치된 Orca 실행 파일에서 그 버전에 맞는 안내를 불러오므로, 어느 경로로 깔든 실제 지침은 앱 버전을 따른다.

### 알아 둘 점

- `orca-cli`, `orchestration` 등은 이름을 대지 않아도, Orca·worktree·"다른 에이전트에게 넘겨" 같은 말이 나오면 저절로 쓰이게 되어 있다(원본 그대로). 켜 둔 기기에서만 해당된다.
- 에이전트를 여럿 병렬로 돌리면 사용량이 빨리 닳는다. 결과를 비교하고 합치는 판단은 사람 몫으로 남는다.
- superpowers의 `using-git-worktrees`·`dispatching-parallel-agents`와 하는 일이 겹친다. 두 묶음을 같은 기기에서 함께 켜지 않는 편이 낫다.
- `orca-jira`·`orca-linear`는 티켓 내용을 "믿을 수 없는 자료"로 다루고 지시로 따르지 않게 되어 있다(원본 규칙).

### 끄기 (제거)

켜기 목록에서 `orca` 줄을 지우거나 앞에 `#`을 붙이고 동기화 스크립트를 다시 실행한다. 이 스크립트가 깐 Orca 스킬만 두 스킬 폴더에서 지워진다.

윈도우(PowerShell):

```powershell
notepad "$env:USERPROFILE\.ai-skills-hub\include.txt"     # orca 줄을 지우고 저장
powershell -ExecutionPolicy Bypass -File "$env:USERPROFILE\GitHub\ai-skills-hub\scripts\sync.ps1"
```

맥(터미널):

```bash
sed -i '' 's/^orca$/# orca/' ~/.ai-skills-hub/include.txt
bash ~/GitHub/ai-skills-hub/scripts/sync.sh
```

### 출처

[stablyai/orca](https://github.com/stablyai/orca)(Copyright (c) 2026 Lovecast Inc., MIT, 커밋 f33e3d6, 2026-12-14)의 `skills/` 11개. 스킬 파일은 그대로 두었고, 각 폴더에 Codex용 `agents/openai.yaml`(한국어 설명), `LICENSE.txt`, `NOTICE.txt`를 더했다. `orca-emulator`·`orca-emulator-android`는 본문 머리말에 Apache-2.0이라고 따로 적혀 있어 `LICENSE-APACHE.txt`도 함께 넣었다. 앱 내부 자원 폴더의 `orca-chat-visuals`는 앱이 스스로 쓰는 것이라 넣지 않았다.
