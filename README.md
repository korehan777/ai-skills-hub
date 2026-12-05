# AI Skills Hub

Claude Code와 OpenAI Codex에서 함께 쓰는 스킬 모음. 각 스킬은 `skills/<이름>/` 폴더 하나이고, `SKILL.md`(공통)와 `agents/openai.yaml`(Codex용 표시 정보)을 담는다.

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

## 설치

### 권장: 동기화 스크립트 (기기마다 실행)

맥, 윈도우 데스크톱, 노트북처럼 여러 기기를 쓸 때는 기기마다 아래 스크립트를 실행한다. 스크립트는 GitHub 최신본을 받은 뒤, hub의 스킬을 Claude Code(`~/.claude/skills`)와 Codex(`~/.agents/skills`)에 설치·갱신한다.

- 바뀐 스킬만 다시 복사하고, hub에서 빠진 스킬은 지운다.
- `ar_s`처럼 hub에 없는 스킬 폴더는 건드리지 않는다.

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
