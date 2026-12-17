@echo off
setlocal
docker compose --project-directory "%~dp0." --env-file "%~dp0.env" stop
set "result=%errorlevel%"
pause
exit /b %result%
