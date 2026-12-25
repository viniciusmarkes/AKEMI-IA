@echo off
setlocal
cd /d "%~dp0"
if not exist .env (
 echo Configure primeiro o arquivo .env com GEMINI_API_KEY.
 pause
 exit /b 1
)
.venv\Scripts\python.exe criar_voz_akemi.py
pause
