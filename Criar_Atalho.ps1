$ErrorActionPreference = 'Stop'
$Desktop = [Environment]::GetFolderPath('DesktopDirectory')
if ([string]::IsNullOrWhiteSpace($Desktop)) { $Desktop = Join-Path $env:USERPROFILE 'Desktop' }
if (-not (Test-Path -LiteralPath $Desktop)) { New-Item -ItemType Directory -Path $Desktop -Force | Out-Null }
$ShortcutPath = Join-Path $Desktop 'LAM+ LineScan QC.lnk'
$Target = Join-Path $PSScriptRoot 'Abrir_LAMplus.bat'
# Versioned icon filename forces Windows to refresh the shortcut icon cache.
$Icon = Join-Path $PSScriptRoot 'lamplus_v1.2.0.ico'

# Remove the previous shortcut before recreating it with the new icon.
if (Test-Path -LiteralPath $ShortcutPath) {
    Remove-Item -LiteralPath $ShortcutPath -Force
}
if (-not (Test-Path -LiteralPath $Target)) { throw "Launcher not found: $Target" }
$WshShell = New-Object -ComObject WScript.Shell
$Shortcut = $WshShell.CreateShortcut($ShortcutPath)
$Shortcut.TargetPath = $Target
$Shortcut.WorkingDirectory = $PSScriptRoot
if (Test-Path -LiteralPath $Icon) { $Shortcut.IconLocation = $Icon }
$Shortcut.Save()
if (-not (Test-Path -LiteralPath $ShortcutPath)) { throw "Shortcut was not created: $ShortcutPath" }
Write-Host "Atalho criado em: $ShortcutPath"
