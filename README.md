# AI Skills Hub

Claude Code와 OpenAI Codex에서 함께 쓰는 스킬 모음. 각 스킬은 `skills/<이름>/` 폴더 하나이고, `SKILL.md`(공통)와 `agents/openai.yaml`(Codex용 표시 정보)을 담는다.

## 스킬

| 이름 | 하는 일 |
|---|---|
| [grill-me](skills/grill-me/SKILL.md) | 계획·설계를 다듬는 집요한 인터뷰 |
| [pdf-hanmarkup](skills/pdf-hanmarkup/SKILL.md) | PDF에 문학 작품 분석 표시(밑줄·도형·묶음선·화살표·주석)와 표·흐름도·관계도 그리기 |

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

## pdf-hanmarkup 준비물

파이썬 3.9 이상과 PyMuPDF.

```bash
pip install pymupdf fonttools
```
