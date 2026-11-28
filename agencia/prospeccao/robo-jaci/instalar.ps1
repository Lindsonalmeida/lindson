# Robô Jaci · instalador (conta Lindson, 28/11/2026). Separado do time VIRTÙ (pasta, sessão e token próprios).
$ErrorActionPreference = 'Stop'
$pasta = Split-Path -Parent $MyInvocation.MyCommand.Path; Set-Location $pasta
Write-Host "`n=== Robô WhatsApp da Clínica Dra. Jaci ===`nPasta: $pasta`n"
if (-not (Get-Command node -ErrorAction SilentlyContinue)) { Write-Host 'Falta o Node.js. Instale em https://nodejs.org (botão LTS) e rode de novo.'; exit 1 }
if (-not (Test-Path (Join-Path $pasta 'token.txt'))) {
  $t = Read-Host 'Cole o token do Robô Jaci (SDR_JACI_TOKEN; é diferente do token do VIRTÙ)'
  Set-Content -Path (Join-Path $pasta 'token.txt') -Value $t.Trim() -NoNewline -Encoding ascii
}
Write-Host 'Instalando (1 a 3 minutos)...'
$env:PUPPETEER_SKIP_DOWNLOAD = 'true'; $env:PUPPETEER_SKIP_CHROMIUM_DOWNLOAD = 'true'
& npm install --no-audit --no-fund | Out-Null
$sh = New-Object -ComObject WScript.Shell
$l = $sh.CreateShortcut((Join-Path ([Environment]::GetFolderPath('Desktop')) 'Robô Jaci.lnk'))
$l.TargetPath = Join-Path $pasta 'iniciar.cmd'; $l.WorkingDirectory = $pasta; $l.Save()
$l = $sh.CreateShortcut((Join-Path ([Environment]::GetFolderPath('Desktop')) 'Importar contatos Jaci.lnk'))
$l.TargetPath = Join-Path $pasta 'importar.cmd'; $l.WorkingDirectory = $pasta; $l.Save()
$l = $sh.CreateShortcut((Join-Path ([Environment]::GetFolderPath('Desktop')) 'Importar grupo Jaci.lnk'))
$l.TargetPath = Join-Path $pasta 'importar-grupo.cmd'; $l.WorkingDirectory = $pasta; $l.Save()
Write-Host "`nPronto. Ícones 'Robô Jaci', 'Importar contatos Jaci' e 'Importar grupo Jaci' na Área de Trabalho."
