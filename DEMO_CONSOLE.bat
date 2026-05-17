@echo off
setlocal
title Campus Navigation - Quick Demo
color 0B
cls

echo.
echo ==========================================
echo   SMART CAMPUS NAVIGATION SYSTEM
echo   Quick Algorithm Comparison Demo
echo ==========================================
echo.

set "BASEDIR=%~dp0"
set "VENV_PY=%BASEDIR%.venv\Scripts\python.exe"

cd /d "%BASEDIR%"
if exist "%VENV_PY%" (
	echo Using venv: %VENV_PY%
	"%VENV_PY%" "%BASEDIR%demo.py"
) else (
	echo Using system Python launcher
	py "%BASEDIR%demo.py"
)

echo.
echo ==========================================
echo   Press any key to exit...
echo ==========================================
pause >nul
endlocal
