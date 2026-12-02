#!/usr/bin/env bash
# ai-skills-hub 동기화 (맥·리눅스)
#   bash scripts/sync.sh [--dry-run] [--no-pull] [--target all|claude|codex] [--home DIR]
# GitHub 최신본을 받고, hub의 스킬을 Claude Code(~/.claude/skills)와
# Codex(~/.agents/skills)에 설치·갱신한다. 기기별 제외 목록:
# ~/.ai-skills-hub/exclude.txt (한 줄에 스킬 이름 하나, # 뒤는 메모)
# --home은 시험용: 홈 폴더 대신 이 폴더 아래에서만 작업한다.
set -u

DRY=0; PULL=1; TARGET=all; H="$HOME"
while [ $# -gt 0 ]; do
  case "$1" in
    --dry-run) DRY=1 ;;
    --no-pull) PULL=0 ;;
    --target) shift; TARGET="${1:-all}" ;;
    --home) shift; H="${1:?--home 뒤에 폴더}" ;;
    -h|--help) sed -n '2,8p' "$0"; exit 0 ;;
    *) echo "알 수 없는 옵션: $1" >&2; exit 2 ;;
  esac
  shift
done
case "$TARGET" in all|claude|codex) ;; *) echo "--target은 all, claude, codex 중 하나" >&2; exit 2 ;; esac

HUB="$(cd "$(dirname "$0")/.." && pwd)"
STATE="$H/.ai-skills-hub"
EXCLUDE="$STATE/exclude.txt"
LEGACY="$H/.codex/skills"
NEW=0; UPD=0; SAME=0; DEL=0

act() { # $1 = 메시지, 나머지 = 명령
  local msg="$1"; shift
  if [ $DRY -eq 1 ]; then echo "  (시험) $msg"; else "$@" && echo "  $msg"; fi
}

# 1. 최신본 받기
if [ $PULL -eq 1 ]; then
  echo "[1/3] GitHub 최신본 받기: $HUB"
  if [ -n "$(git -C "$HUB" status --porcelain)" ]; then
    echo "  주의: 이 기기의 저장소에 커밋하지 않은 변경이 있습니다. 그대로 진행합니다."
  fi
  if ! git -C "$HUB" pull --ff-only; then
    echo "  git pull 실패: 다른 기기에서 올린 변경과 충돌했을 수 있습니다. 해결한 뒤 다시 실행하세요." >&2
    exit 1
  fi
else
  echo "[1/3] 최신본 받기 건너뜀 (--no-pull)"
fi

# 2. 스킬 목록과 제외 목록
SKILLS=""
for d in "$HUB"/skills/*/; do
  n="$(basename "$d")"
  [ -f "$d/SKILL.md" ] && SKILLS="$SKILLS $n"
done
if [ ! -f "$EXCLUDE" ] && [ $DRY -eq 0 ]; then
  mkdir -p "$STATE"
  {
    echo "# 이 기기에 설치하지 않을 스킬 이름을 한 줄에 하나씩 적는다. # 뒤는 메모."
    echo "# 지금 hub에 있는 스킬:$SKILLS"
  } > "$EXCLUDE"
fi
EXCL=""
if [ -f "$EXCLUDE" ]; then
  EXCL="$(sed -e 's/#.*$//' -e 's/[[:space:]]//g' "$EXCLUDE" | grep -v '^$' | tr '\n' ' ')"
fi
has() { case " $2 " in *" $1 "*) return 0 ;; esac; return 1; }
WANT=""; for s in $SKILLS; do has "$s" "$EXCL" || WANT="$WANT $s"; done
echo "[2/3] 설치할 스킬:${WANT:- (없음)}"
[ -n "$EXCL" ] && echo "      제외(이 기기): $EXCL"

# 3. 대상 폴더마다 설치·갱신·제거
echo "[3/3] 스킬 폴더 맞추기 (홈: $H)"
for k in claude codex; do
  [ "$TARGET" = all ] || [ "$TARGET" = "$k" ] || continue
  if [ $k = claude ]; then DIR="$H/.claude/skills"; else DIR="$H/.agents/skills"; fi
  MAN="$STATE/installed-$k.txt"
  echo " - $k: $DIR"
  [ $DRY -eq 1 ] || mkdir -p "$DIR"
  for s in $WANT; do
    src="$HUB/skills/$s"; dst="$DIR/$s"
    if [ -d "$dst" ]; then
      if diff -rq "$src" "$dst" >/dev/null 2>&1; then SAME=$((SAME+1)); continue; fi
      act "갱신  $s" sh -c 'rm -rf "$2" && cp -R "$1" "$2"' _ "$src" "$dst"; UPD=$((UPD+1))
    else
      act "설치  $s" cp -R "$src" "$dst"; NEW=$((NEW+1))
    fi
  done
  PREV=""; [ -f "$MAN" ] && PREV="$(tr '\n' ' ' < "$MAN")"
  for s in $PREV $EXCL; do
    has "$s" "$WANT" && continue
    has "$s" "$SKILLS" || has "$s" "$PREV" || continue   # hub 스킬이거나 이 스크립트가 깐 것만
    case "$s" in */*|.*|"") continue ;; esac
    if [ -d "$DIR/$s" ]; then act "제거  $s" rm -rf "$DIR/$s"; DEL=$((DEL+1)); fi
  done
  if [ $k = codex ] && [ -d "$LEGACY" ]; then
    for s in $SKILLS; do
      [ -d "$LEGACY/$s" ] && { act "예전 위치 정리  ~/.codex/skills/$s" rm -rf "$LEGACY/$s"; DEL=$((DEL+1)); }
    done
  fi
  if [ $DRY -eq 0 ]; then mkdir -p "$STATE"; printf '%s\n' $WANT > "$MAN"; fi
done

echo "완료: 새로 설치 $NEW, 갱신 $UPD, 그대로 $SAME, 제거 $DEL$([ $DRY -eq 1 ] && echo ' (시험 실행이라 바뀐 것 없음)')"
echo "Claude Code·Codex는 새 세션부터 반영됩니다."
