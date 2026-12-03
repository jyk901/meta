# Obsidian 볼트에 Claude 설정 키트를 설치한다 (Windows PowerShell용).
# 사용: powershell -ExecutionPolicy Bypass -File .\setup.ps1 "<볼트 경로>"
#   - 볼트가 없으면 새로 만든다.
#   - 이미 있는 파일은 덮어쓰지 않는다.
param([Parameter(Mandatory = $true)][string]$Vault)

$ErrorActionPreference = "Stop"
$Here = Split-Path -Parent $MyInvocation.MyCommand.Path
New-Item -ItemType Directory -Force -Path $Vault | Out-Null
$Vault = (Resolve-Path $Vault).Path

function Copy-IfMissing([string]$Src, [string]$Dst) {
    $rel = $Dst.Substring($Vault.Length).TrimStart('\', '/')
    if (Test-Path $Dst) {
        Write-Host "건너뜀(이미 있음): $rel"
    } else {
        New-Item -ItemType Directory -Force -Path (Split-Path -Parent $Dst) | Out-Null
        Copy-Item $Src $Dst
        Write-Host "복사: $rel"
    }
}

$Template = Join-Path $Here "vault-template"
Get-ChildItem -Path $Template -Recurse -File -Force | ForEach-Object {
    $rel = $_.FullName.Substring($Template.Length).TrimStart('\', '/')
    Copy-IfMissing $_.FullName (Join-Path $Vault $rel)
}
Copy-IfMissing (Join-Path $Here "scripts\vault.py") (Join-Path $Vault "scripts\vault.py")
foreach ($d in "00 Inbox", "10 Daily", "20 Notes", "30 Projects", "90 Templates") {
    New-Item -ItemType Directory -Force -Path (Join-Path $Vault $d) | Out-Null
}

Write-Host ""
Write-Host "설치 완료: $Vault"
Write-Host "다음 단계:"
Write-Host "  1) Obsidian에서 'Open folder as vault'로 위 폴더를 연다."
Write-Host "  2) PowerShell에서:  cd `"$Vault`"; claude"
Write-Host "  3) Claude에게 '/daily-note' 또는 '/process-inbox' 를 시켜 본다."
