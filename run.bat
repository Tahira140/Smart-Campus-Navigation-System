@echo off
setlocal
echo ========================================
echo Smart Campus Navigation System
echo ========================================
echo.

REM Resolve project directory
set "BASEDIR=%~dp0"

REM Prefer workspace virtualenv if available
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
