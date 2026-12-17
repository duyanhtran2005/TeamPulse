@echo off
setlocal
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%~dp0setup.ps1" -SeedDemo -Test
set "result=%errorlevel%"
if not "%result%"=="0" echo Database startup failed. Read the error above.
pause
exit /b %result%
