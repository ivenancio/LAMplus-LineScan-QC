@echo off
setlocal
cd /d "%~dp0"
where py >nul 2>nul
if errorlevel 1 (
  echo Python nao encontrado. Instale Python 3.12 e marque Add Python to PATH.
  pause
  exit /b 1
)
if not exist .venv py -3.12 -m venv .venv
if errorlevel 1 (echo Falha ao criar ambiente Python.& pause & exit /b 1)
call .venv\Scripts\activate.bat
python -m pip install --upgrade pip
if errorlevel 1 (echo Falha ao atualizar pip.& pause & exit /b 1)
python -m pip install -r requirements.txt
if errorlevel 1 (echo Falha ao instalar dependencias.& pause & exit /b 1)
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0Criar_Atalho.ps1"
if errorlevel 1 (echo Nao foi possivel criar o atalho. Use Abrir_LAMplus.bat para iniciar.)
echo Instalacao concluida. Abra LAM+ LineScan QC na Area de Trabalho.
powershell -NoProfile -Command "$m=@('Instalação concluída. Pode trazer os testemunhos!','Sobreviveu à instalação. Já é um bom começo.','Agora sim: seu laboratório está oficialmente mais colorido.','Instalado com sucesso. Nenhum sedimento foi compactado nesse processo.','Foi mais rápido que uma mudança climática abrupta!'); Write-Host ('  ' + (Get-Random -InputObject $m)) -ForegroundColor DarkGray"
pause
