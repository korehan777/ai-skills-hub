<#
ai-skills-hub 동기화 (윈도우)
  powershell -ExecutionPolicy Bypass -File scripts\sync.ps1 [-DryRun] [-NoPull] [-Target all|claude|codex] [-HomeDir <폴더>]
GitHub 최신본을 받고, hub의 스킬을 Claude Code(%USERPROFILE%\.claude\skills)와
Codex(%USERPROFILE%\.agents\skills)에 설치·갱신한다. 기기별 제외 목록:
%USERPROFILE%\.ai-skills-hub\exclude.txt (한 줄에 스킬 이름 하나, # 뒤는 메모)
-HomeDir는 시험용: 홈 폴더 대신 이 폴더 아래에서만 작업한다.
#>
param(
  [switch]$DryRun,
  [switch]$NoPull,
  [ValidateSet('all', 'claude', 'codex')][string]$Target = 'all',
  [string]$HomeDir = $HOME
)
$ErrorActionPreference = 'Continue'
$Hub = Split-Path -Parent $PSScriptRoot
$State = Join-Path $HomeDir '.ai-skills-hub'
$ExcludeFile = Join-Path $State 'exclude.txt'
$Legacy = Join-Path $HomeDir '.codex\skills'
$Utf8 = New-Object System.Text.UTF8Encoding $false
$script:n = @{ new = 0; upd = 0; same = 0; del = 0 }

function Do-Act([string]$Msg, [scriptblock]$Body) {
  if ($DryRun) { Write-Host "  (시험) $Msg"; return }
  try { & $Body; Write-Host "  $Msg" }
  catch { Write-Host "  실패: $Msg - $($_.Exception.Message)" -ForegroundColor Red }
}

function Get-Fingerprint([string]$Dir) {
  $base = (Resolve-Path $Dir).Path.TrimEnd('\')
  $lines = Get-ChildItem -LiteralPath $base -Recurse -File -Force | Sort-Object FullName | ForEach-Object {
    $_.FullName.Substring($base.Length) + '|' + (Get-FileHash -LiteralPath $_.FullName -Algorithm SHA1).Hash
  }
  return ($lines -join "`n")
}

function Test-SafeName([string]$s) {
  return ($s -and $s -notmatch '[\\/:]' -and -not $s.StartsWith('.'))
}

# 1. 최신본 받기
if (-not $NoPull) {
  Write-Host "[1/3] GitHub 최신본 받기: $Hub"
  if (git -C $Hub status --porcelain) {
    Write-Host "  주의: 이 기기의 저장소에 커밋하지 않은 변경이 있습니다. 그대로 진행합니다." -ForegroundColor Yellow
  }
  git -C $Hub pull --ff-only
  if ($LASTEXITCODE -ne 0) {
    Write-Host "  git pull 실패: 다른 기기에서 올린 변경과 충돌했을 수 있습니다. 해결한 뒤 다시 실행하세요." -ForegroundColor Red
    exit 1
  }
} else {
  Write-Host "[1/3] 최신본 받기 건너뜀 (-NoPull)"
}

# 2. 스킬 목록과 제외 목록
$skills = @(Get-ChildItem -LiteralPath (Join-Path $Hub 'skills') -Directory |
  Where-Object { Test-Path -LiteralPath (Join-Path $_.FullName 'SKILL.md') } | ForEach-Object { $_.Name })
if (-not (Test-Path -LiteralPath $ExcludeFile) -and -not $DryRun) {
  New-Item -ItemType Directory -Force $State | Out-Null
  $tpl = @(
    '# 이 기기에 설치하지 않을 스킬 이름을 한 줄에 하나씩 적는다. # 뒤는 메모.',
    ('# 지금 hub에 있는 스킬: ' + ($skills -join ' '))
  )
  [IO.File]::WriteAllLines($ExcludeFile, [string[]]$tpl, $Utf8)
}
$exclude = @()
if (Test-Path -LiteralPath $ExcludeFile) {
  $exclude = @([IO.File]::ReadAllLines($ExcludeFile, $Utf8) | ForEach-Object { ($_ -replace '#.*$', '').Trim() } | Where-Object { $_ })
}
$want = @($skills | Where-Object { $exclude -notcontains $_ })
Write-Host ("[2/3] 설치할 스킬: " + $(if ($want.Count) { $want -join ' ' } else { '(없음)' }))
if ($exclude.Count) { Write-Host ("      제외(이 기기): " + ($exclude -join ' ')) }

# 3. 대상 폴더마다 설치·갱신·제거
Write-Host "[3/3] 스킬 폴더 맞추기 (홈: $HomeDir)"
$targets = [ordered]@{}
if ($Target -eq 'all' -or $Target -eq 'claude') { $targets['claude'] = Join-Path $HomeDir '.claude\skills' }
if ($Target -eq 'all' -or $Target -eq 'codex') { $targets['codex'] = Join-Path $HomeDir '.agents\skills' }

foreach ($k in $targets.Keys) {
  $dir = $targets[$k]
  $man = Join-Path $State "installed-$k.txt"
  Write-Host " - ${k}: $dir"
  if (-not $DryRun) { New-Item -ItemType Directory -Force $dir | Out-Null }

  foreach ($s in $want) {
    $src = Join-Path $Hub "skills\$s"; $dst = Join-Path $dir $s
    if (Test-Path -LiteralPath $dst) {
      if ((Get-Fingerprint $src) -eq (Get-Fingerprint $dst)) { $script:n.same++; continue }
      Do-Act "갱신  $s" { Remove-Item -LiteralPath $dst -Recurse -Force -ErrorAction Stop; Copy-Item -LiteralPath $src -Destination $dst -Recurse -ErrorAction Stop }
      $script:n.upd++
    } else {
      Do-Act "설치  $s" { Copy-Item -LiteralPath $src -Destination $dst -Recurse -ErrorAction Stop }
      $script:n.new++
    }
  }

  $prev = @()
  if (Test-Path -LiteralPath $man) { $prev = @([IO.File]::ReadAllLines($man, $Utf8) | Where-Object { $_ }) }
  foreach ($s in @($prev + $exclude | Select-Object -Unique)) {
    if ($want -contains $s) { continue }
    if (-not (($skills -contains $s) -or ($prev -contains $s))) { continue }   # hub 스킬이거나 이 스크립트가 깐 것만
    if (-not (Test-SafeName $s)) { continue }
    $dst = Join-Path $dir $s
    if (Test-Path -LiteralPath $dst) {
      Do-Act "제거  $s" { Remove-Item -LiteralPath $dst -Recurse -Force -ErrorAction Stop }
      $script:n.del++
    }
  }

  if ($k -eq 'codex' -and (Test-Path -LiteralPath $Legacy)) {
    foreach ($s in $skills) {
      $old = Join-Path $Legacy $s
      if (Test-Path -LiteralPath $old) {
        Do-Act "예전 위치 정리  .codex\skills\$s" { Remove-Item -LiteralPath $old -Recurse -Force -ErrorAction Stop }
        $script:n.del++
      }
    }
  }

  if (-not $DryRun) {
    New-Item -ItemType Directory -Force $State | Out-Null
    [IO.File]::WriteAllLines($man, [string[]]$want, $Utf8)
  }
}

$tail = if ($DryRun) { ' (시험 실행이라 바뀐 것 없음)' } else { '' }
Write-Host ("완료: 새로 설치 {0}, 갱신 {1}, 그대로 {2}, 제거 {3}{4}" -f $script:n.new, $script:n.upd, $script:n.same, $script:n.del, $tail)
Write-Host "Claude Code·Codex는 새 세션부터 반영됩니다."
