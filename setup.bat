@echo off
setlocal
echo ========================================
echo Smart Campus Navigation System - Setup
echo ========================================
echo.

set "BASEDIR=%~dp0"
set "VENV_PY=%BASEDIR%.venv\Scripts\python.exe"

echo Installing dependencies...
if exist "%VENV_PY%" (
	echo Using venv: %VENV_PY%
	"%VENV_PY%" -m pip install --upgrade pip
	"%VENV_PY%" -m pip install -r "%BASEDIR%requirements.txt"
) else (
	echo Using system Python launcher
	py -m pip install --upgrade pip
	py -m pip install -r "%BASEDIR%requirements.txt"
)

echo.
echo ========================================
echo Generating campus data...
if exist "%VENV_PY%" (
	"%VENV_PY%" "%BASEDIR%src\graph_builder.py"
) else (
	py "%BASEDIR%src\graph_builder.py"
)

echo.
echo ========================================
echo Setup complete!
echo.
echo To run the project:
echo   Use START_PROJECT.bat or run.bat
echo.
pause
endlocal
