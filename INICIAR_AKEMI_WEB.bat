@echo off
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
  py -m venv .venv
)
call .venv\Scripts\activate.bat
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
set PYTHONPATH=%CD%\CORE
set MEILIN_DB_PATH=%CD%\DATABASE\akemi.sqlite3
if exist "CONFIGURACAO\.env" for /f "usebackq tokens=1,* delims==" %%A in ("CONFIGURACAO\.env") do if not "%%A"=="" set "%%A=%%B"
python -m streamlit run CORE\app.py
pause
