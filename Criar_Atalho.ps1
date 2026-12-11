$ErrorActionPreference = 'Stop'
$Desktop = [Environment]::GetFolderPath('DesktopDirectory')
if ([string]::IsNullOrWhiteSpace($Desktop)) { $Desktop = Join-Path $env:USERPROFILE 'Desktop' }
if (-not (Test-Path -LiteralPath $Desktop)) { New-Item -ItemType Directory -Path $Desktop -Force | Out-Null }
$ShortcutPath = Join-Path $Desktop 'LAM+ LineScan QC v2 TEST.lnk'
$Target = Join-Path $PSScriptRoot 'Abrir_LAMplus.bat'
$Icon = Join-Path $PSScriptRoot 'lamplus.ico'
if (-not (Test-Path -LiteralPath $Target)) { throw "Launcher not found: $Target" }
$WshShell = New-Object -ComObject WScript.Shell
$Shortcut = $WshShell.CreateShortcut($ShortcutPath)
$Shortcut.TargetPath = $Target
$Shortcut.WorkingDirectory = $PSScriptRoot
if (Test-Path -LiteralPath $Icon) { $Shortcut.IconLocation = $Icon }
$Shortcut.Save()
if (-not (Test-Path -LiteralPath $ShortcutPath)) { throw "Shortcut was not created: $ShortcutPath" }
Write-Host "Atalho criado em: $ShortcutPath"
