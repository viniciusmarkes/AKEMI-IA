@echo off
setlocal
cd /d "%~dp0"
where py >nul 2>nul
if errorlevel 1 (
  echo Python 3 nao encontrado. Instale Python 3 para Windows e marque "Add Python to PATH".
  pause
  exit /b 1
)
if not exist .env (
  copy .env.example .env >nul
  echo Foi criado .env a partir do modelo.
  echo Abra .env no Bloco de Notas e informe a chave Gemini, uma senha forte e um segredo aleatorio.
  notepad .env
  echo Salve e feche o Bloco de Notas. Depois execute este arquivo novamente.
  pause
  exit /b 0
)
if not exist .venv\Scripts\python.exe py -3 -m venv .venv
.venv\Scripts\python.exe -m pip install --upgrade pip
.venv\Scripts\python.exe -m pip install -r requirements.txt
if errorlevel 1 (
  echo Falha ao instalar dependencias.
  pause
  exit /b 1
)
echo Iniciando Akemi Desktop local. Para encerrar, feche esta janela.
.venv\Scripts\python.exe akemi_desktop_assistida.py
pause
