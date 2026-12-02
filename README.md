# AI Skills Hub

Claude Code와 OpenAI Codex에서 함께 쓰는 스킬 모음. 각 스킬은 `skills/<이름>/` 폴더 하나이고, `SKILL.md`(공통)와 `agents/openai.yaml`(Codex용 표시 정보)을 담는다.

## 스킬

| 이름 | 하는 일 |
|---|---|
| [grill-me](skills/grill-me/SKILL.md) | 계획·설계를 다듬는 집요한 인터뷰 |
| [pdf-hanmarkup](skills/pdf-hanmarkup/SKILL.md) | PDF에 문학 작품 분석 표시(밑줄·도형·묶음선·화살표·주석)와 표·흐름도·관계도 그리기 |
| [playground](skills/playground/SKILL.md) | 조작 패널·실시간 미리보기·프롬프트 복사가 있는 HTML 플레이그라운드 만들기 |
| [karpathy-guidelines](skills/karpathy-guidelines/SKILL.md) | 코드를 짜거나 고칠 때 흔한 실수를 막는 행동 지침(가정 밝히기·단순하게·필요한 곳만·검증 기준) |

## 설치

스킬 폴더를 통째로 사용자 스킬 폴더에 복사한다.

| | Claude Code | OpenAI Codex |
|---|---|---|
| 맥·리눅스 | `~/.claude/skills/<이름>/` | `~/.codex/skills/<이름>/` |
| 윈도우 | `%USERPROFILE%\.claude\skills\<이름>\` | `%USERPROFILE%\.codex\skills\<이름>\` |

맥·리눅스:

```bash
git clone https://github.com/korehan777/ai-skills-hub.git
cp -R ai-skills-hub/skills/pdf-hanmarkup ~/.claude/skills/
cp -R ai-skills-hub/skills/pdf-hanmarkup ~/.codex/skills/
```

윈도우(PowerShell):

```powershell
git clone https://github.com/korehan777/ai-skills-hub.git
Copy-Item -Recurse ai-skills-hub\skills\pdf-hanmarkup "$env:USERPROFILE\.claude\skills\"
Copy-Item -Recurse ai-skills-hub\skills\pdf-hanmarkup "$env:USERPROFILE\.codex\skills\"
```

복사한 뒤 새 세션을 열면 스킬이 잡힌다.

## 제거

스킬은 폴더 하나이므로 그 폴더를 지우면 제거된다. 지운 뒤 새 세션을 열면 목록에서 사라진다(이미 열려 있는 세션에는 끝날 때까지 남아 보일 수 있다). 아래는 `pdf-hanmarkup`을 지우는 보기이고, 다른 스킬은 이름만 바꾸면 된다.

맥·리눅스:

```bash
rm -rf ~/.claude/skills/pdf-hanmarkup
rm -rf ~/.codex/skills/pdf-hanmarkup
```

윈도우(PowerShell):

```powershell
Remove-Item -Recurse -Force "$env:USERPROFILE\.claude\skills\pdf-hanmarkup"
Remove-Item -Recurse -Force "$env:USERPROFILE\.codex\skills\pdf-hanmarkup"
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
| OpenAI | `~/.codex/skills/` (Codex), ChatGPT에 zip 업로드 | `AGENTS.md` (Codex), ChatGPT 프로젝트 지침 |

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
