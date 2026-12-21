# Animation kit setup (Windows). Run from the kit folder:
#   powershell -ExecutionPolicy Bypass -File .\setup.ps1
# Options:
#   -SkipEditor   don't download the Rigby2D editor (renders then need Playwright Chromium instead)
#   -SkipCodex    don't install the Codex CLI (no image tool)
# Safe to run again: finished steps are skipped.
param([switch]$SkipEditor, [switch]$SkipCodex)
$ErrorActionPreference = 'Stop'
$Kit = $PSScriptRoot
$Vendor = Join-Path $Kit 'vendor'

# Pinned versions (the ones this kit was tested with)
$RigbyRepo   = 'https://github.com/jaisurya-dev-art/rigby2d.git'
$RigbyCommit = 'd073a787bac5f4545b0e7baf3172d0ae1a1256b7'   # Rigby2D 0.6.2, 18 Dec 2026
$EditorUrl   = 'https://github.com/jaisurya-dev-art/rigby2d/releases/download/v0.6.2/Rigby2D_0.6.2_x64_portable.exe'
$EditorSha   = '24ec81604eafa3445a97d70574083e62bc7005f58a05a3a1153961f1f6aa5082'
$ModelUrl    = 'https://storage.googleapis.com/mediapipe-models/pose_landmarker/pose_landmarker_full/float16/latest/pose_landmarker_full.task'
$ModelSha    = '4eaa5eb7a98365221087693fcc286334cf0858e2eb6e15b506aa4a7ecdcec4ad'

function Say($m)  { Write-Host "`n== $m" -ForegroundColor Cyan }
function Ok($m)   { Write-Host "   ok  $m" -ForegroundColor Green }
function Warn($m) { Write-Host "   !!  $m" -ForegroundColor Yellow }
function Have($c) { [bool](Get-Command $c -ErrorAction SilentlyContinue) }
function Run($exe, [string[]]$a) {
  & $exe @a
  if ($LASTEXITCODE -ne 0) { throw "failed ($LASTEXITCODE): $exe $($a -join ' ')" }
}
function Get-File($url, $out, $sha, [switch]$Strict) {
  if (Test-Path $out) {
    if ((Get-FileHash $out -Algorithm SHA256).Hash.ToLower() -eq $sha) { Ok "$(Split-Path $out -Leaf) already here"; return }
    Remove-Item $out -Force
  }
  [Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
  $ProgressPreference = 'SilentlyContinue'
  Invoke-WebRequest -Uri $url -OutFile $out -UseBasicParsing
  $got = (Get-FileHash $out -Algorithm SHA256).Hash.ToLower()
  if ($got -eq $sha) { Ok "$(Split-Path $out -Leaf) downloaded, checksum matches" }
  elseif ($Strict) { Remove-Item $out -Force; throw "checksum mismatch for $url (got $got). Not installed." }
  else { Warn "$(Split-Path $out -Leaf): checksum differs from the tested file (the source has a newer version). Kept it." }
}

# 1. Programs that must already be installed
Say 'Checking programs'
$missing = @()
if (Have git) { Ok (git --version) } else { $missing += 'Git:     winget install Git.Git' }
if (Have node) {
  $nv = (node --version).TrimStart('v'); Ok "Node $nv"
  if ([int]$nv.Split('.')[0] -lt 20) { $missing += 'Node 20 or newer:  winget install OpenJS.NodeJS.LTS' }
} else { $missing += 'Node:    winget install OpenJS.NodeJS.LTS' }
$py = $null
if (Have py) {
  foreach ($v in '3.12', '3.11', '3.10') {
    try { $null = & py "-$v" -c "1" 2>&1 } catch { }
    if ($LASTEXITCODE -eq 0) { $py = @('py', "-$v"); break }
  }
}
if (-not $py -and (Have python)) {
  $pv = & python -c "import sys; print('%d.%d' % sys.version_info[:2])"
  if ($pv -in '3.10', '3.11', '3.12') { $py = @('python') }
}
if ($py) { Ok "Python for the tools: $($py -join ' ')" } else { $missing += 'Python 3.10-3.12 (MediaPipe has no build for 3.13):  winget install Python.Python.3.12' }
if (Have ffmpeg) { Ok 'ffmpeg' } else { Warn 'ffmpeg not found (needed for MP4 and side-by-side videos):  winget install Gyan.FFmpeg' }
if ($missing.Count) {
  Write-Host "`nInstall these first, open a NEW PowerShell window, then run setup again:" -ForegroundColor Red
  $missing | ForEach-Object { Write-Host "   $_" }
  exit 1
}
New-Item -ItemType Directory -Force $Vendor, (Join-Path $Vendor 'models'), (Join-Path $Kit 'work') | Out-Null

# 2. Rigby2D source (command line, mocap solver, 70 tools)
Say 'Rigby2D source'
$rig = Join-Path $Vendor 'rigby2d'
if (-not (Test-Path (Join-Path $rig '.git'))) { Run git @('clone', '--quiet', $RigbyRepo, $rig) }
$head = (git -C $rig rev-parse HEAD).Trim()
if ($head -ne $RigbyCommit) {
  Run git @('-C', $rig, 'fetch', '--quiet', 'origin')
  Run git @('-C', $rig, 'checkout', '--quiet', $RigbyCommit)
}
Ok "at $($RigbyCommit.Substring(0, 7))"
if (-not (Test-Path (Join-Path $rig 'node_modules\sharp'))) {
  Push-Location $rig
  try { Run npm @('install', '--no-audit', '--no-fund') } finally { Pop-Location }
}
Ok 'packages installed'

# 3. Rigby2D editor (portable, GPU renders)
if (-not $SkipEditor) {
  Say 'Rigby2D editor 0.6.2'
  Get-File $EditorUrl (Join-Path $Vendor 'Rigby2D.exe') $EditorSha -Strict
}

# 4. Body tracker model
Say 'MediaPipe pose model'
Get-File $ModelUrl (Join-Path $Vendor 'models\pose_landmarker_full.task') $ModelSha

# 5. Python tools
Say 'Python environment (.venv)'
$venvPy = Join-Path $Kit '.venv\Scripts\python.exe'
if (-not (Test-Path $venvPy)) {
  $pyArgs = @(); if ($py.Count -gt 1) { $pyArgs = $py[1..($py.Count - 1)] }
  Run $py[0] ($pyArgs + @('-m', 'venv', (Join-Path $Kit '.venv')))
}
Run $venvPy @('-m', 'pip', 'install', '--quiet', '--disable-pip-version-check', '-r', (Join-Path $Kit 'requirements.txt'))
Ok 'mediapipe, opencv, numpy'

# 6. Codex CLI (image tool)
if (-not $SkipCodex) {
  Say 'Codex CLI'
  if (-not (Have codex)) { Run npm @('install', '-g', '@openai/codex') }
  Ok 'installed'
  Write-Host '   Sign in once with your own ChatGPT account:  codex login'
}

# 7. Settings
$cfg = Join-Path $Kit 'kit.json'
if (-not (Test-Path $cfg)) { Copy-Item (Join-Path $Kit 'kit.example.json') $cfg; Ok 'kit.json written' }

# 8. Self-check
Say 'Self-check'
$help = node (Join-Path $Kit 'tools\rigby.mjs') --help
if ($LASTEXITCODE -ne 0) { throw 'Rigby2D command line does not start' }
Ok ($help | Select-Object -First 1)
Run $venvPy @((Join-Path $Kit 'tools\selfcheck.py'))
Write-Host "`nDone. Open this folder in Claude Code and ask it to animate a character (skill: studio-animation)." -ForegroundColor Green
