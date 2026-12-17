# Installs this setup into Claude Code on Windows. See README.md.
#   .\install.ps1                          the design pack
#   .\install.ps1 -Packs design,motion     more than one pack
#   .\install.ps1 -Packs all               everything
#   .\install.ps1 -Update                  also replace skills you already have (old copies are backed up)
param(
  [string[]]$Packs = @('design'),
  [switch]$Update,
  [switch]$SkipPlugins,
  [string]$Target = (Join-Path $env:USERPROFILE '.claude')
)
$ErrorActionPreference = 'Stop'
$here = $PSScriptRoot
$Packs = @($Packs | ForEach-Object { $_ -split '[,\s]+' } | Where-Object { $_ })
if ($Packs -contains 'all') { $Packs = @(Get-ChildItem "$here\packs\*.txt" | ForEach-Object { $_.BaseName }) }
$backup = Join-Path $Target ('setup-backup-' + (Get-Date -Format 'yyyyMMdd-HHmmss'))
$script:added = 0; $script:kept = 0; $script:replaced = 0

function Install-Item2([string]$Source, [string]$Kind, [bool]$Replace) {
  $dir = Join-Path $Target $Kind
  New-Item -ItemType Directory -Force -Path $dir | Out-Null
  $to = Join-Path $dir (Split-Path $Source -Leaf)
  if (Test-Path -LiteralPath $to) {
    $isLink = (Get-Item -LiteralPath $to -Force).Attributes -band [IO.FileAttributes]::ReparsePoint
    if (-not $Replace -or $isLink) { $script:kept++; return }
    $b = Join-Path $backup $Kind
    New-Item -ItemType Directory -Force -Path $b | Out-Null
    Move-Item -LiteralPath $to -Destination $b
    $script:replaced++
  } else { $script:added++ }
  Copy-Item -LiteralPath $Source -Destination $to -Recurse -Force
}

# Your own versions in my\skills win over the ones in skills\.
$mine = @(Get-ChildItem "$here\my\skills" -Directory -ErrorAction SilentlyContinue)
foreach ($s in $mine) { Install-Item2 $s.FullName 'skills' $true }
foreach ($p in $Packs) {
  $list = "$here\packs\$p.txt"
  if (-not (Test-Path $list)) { throw "There is no pack called '$p'. Look in the packs folder for the names." }
  foreach ($line in Get-Content $list) {
    $n = $line.Trim()
    if (-not $n -or $n.StartsWith('#') -or ($mine.Name -contains $n)) { continue }
    if (-not (Test-Path "$here\skills\$n")) { Write-Warning "No skill called '$n' (listed in $p.txt)"; continue }
    Install-Item2 "$here\skills\$n" 'skills' $Update
  }
}
foreach ($a in Get-ChildItem "$here\agents\*.md") { Install-Item2 $a.FullName 'agents' $Update }

# my\*.md (brand, rules) are loaded by Claude in every chat through CLAUDE.md.
$utf8 = New-Object Text.UTF8Encoding $false
$claudeMd = Join-Path $Target 'CLAUDE.md'
foreach ($f in Get-ChildItem "$here\my\*.md" | Where-Object Name -ne 'README.md') {
  Copy-Item $f.FullName (Join-Path $Target ('my-' + $f.Name)) -Force
  $ref = '@my-' + $f.Name
  $text = if (Test-Path $claudeMd) { [IO.File]::ReadAllText($claudeMd) } else { '' }
  if (-not $text.Contains($ref)) { [IO.File]::WriteAllText($claudeMd, ($text.TrimEnd() + "`n`n" + $ref + "`n").TrimStart(), $utf8) }
  Write-Host "Loaded your $($f.Name)"
}
$st = Join-Path $Target 'settings.json'
if (Test-Path $st) { Write-Host 'Kept your settings.json. To add the automatic design check, see CUSTOMIZE.md.' }
else { Copy-Item "$here\settings.json" $st; Write-Host 'Added settings.json (automatic design check).' }

Write-Host "Added $script:added, replaced $script:replaced, already there $script:kept."
if ($script:replaced) { Write-Host "Old copies are in $backup" }
if (-not $SkipPlugins) {
  if (Get-Command claude -ErrorAction SilentlyContinue) {
    $ErrorActionPreference = 'Continue'
    foreach ($line in Get-Content "$here\plugins.txt") {
      $l = $line.Trim(); if (-not $l -or $l.StartsWith('#')) { continue }
      Write-Host "> claude $l"; & claude @($l -split '\s+')
    }
  } else { Write-Host 'Plugins skipped: the claude command was not found.' }
}
Write-Host 'Done. Restart Claude to load the skills.'
