@echo off
setlocal
cd /d "%~dp0"
where py >nul 2>nul
if errorlevel 1 (
 echo Python 3 nao encontrado. Instale Python 3 para Windows e marque "Add Python to PATH".
 pause
 exit /b 1
)
if not exist .venv\Scripts\python.exe py -3 -m venv .venv
.venv\Scripts\python.exe -m pip install --upgrade pip
.venv\Scripts\python.exe -m pip install -r requirements.txt
if errorlevel 1 (
 echo Falha ao instalar dependencias.
 pause
 exit /b 1
)
.venv\Scripts\python.exe -m streamlit run app.py
pause
