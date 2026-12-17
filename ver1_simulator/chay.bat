@echo off
REM Chay workflow tren Windows. CMD: chay.bat all  |  PowerShell: .\chay.bat all
chcp 65001 >nul
cd /d "%~dp0"
set "VENV=.venv"
"%VENV%\Scripts\python.exe" --version >nul 2>&1
if errorlevel 1 set "VENV=.venv_runtime"
if not exist "%VENV%\Scripts\python.exe" (
  echo [Lan dau] Tao moi truong ao va cai thu vien...
  python -m venv "%VENV%" || (echo Can cai Python 3.9+ tu python.org, nho tick "Add to PATH" & pause & exit /b 1)
  "%VENV%\Scripts\python.exe" -m pip install -r requirements.txt || (pause & exit /b 1)
)
if "%~1"=="" (
  "%VENV%\Scripts\python.exe" run.py -h
) else (
  "%VENV%\Scripts\python.exe" run.py %*
)
pause
