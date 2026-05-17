@echo off
setlocal
title Smart Campus Navigation System
color 0A
cls

echo.
echo ========================================
echo   SMART CAMPUS NAVIGATION SYSTEM
echo ========================================
echo.
echo Starting application...
echo.

set "BASEDIR=%~dp0"
set "VENV_PY=%BASEDIR%.venv\Scripts\python.exe"

cd /d "%BASEDIR%"
if exist "%VENV_PY%" (
	echo Using venv: %VENV_PY%
	"%VENV_PY%" "%BASEDIR%main.py"
) else (
	echo Using system Python launcher
	py "%BASEDIR%main.py"
)

pause
endlocal
