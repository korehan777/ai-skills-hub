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
