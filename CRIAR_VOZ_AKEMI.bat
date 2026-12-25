@echo off
setlocal
cd /d "%~dp0"
if not exist ".env" (
  echo ERRO: crie o arquivo .env a partir de .env.example e informe GOOGLE_CLOUD_PROJECT.
  pause
  exit /b 1
)
if not exist ".venv\Scripts\python.exe" (
  echo ERRO: ambiente .venv nao encontrado.
  echo Execute primeiro: py -m venv .venv
  echo Depois: .venv\Scripts\python -m pip install -r requirements.txt
  pause
  exit /b 1
)
".venv\Scripts\python.exe" criar_voz_akemi.py
if errorlevel 1 (
  echo.
  echo A criacao da voz falhou. Confira a configuracao do Google Cloud e as permissoes.
)
pause
