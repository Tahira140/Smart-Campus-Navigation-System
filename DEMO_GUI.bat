@echo off
setlocal
title Campus Navigation - GUI Demo
color 0E
cls

echo.
echo ========================================
echo   OPENING GUI MODE...
echo ========================================
echo.
echo Opening graphical interface...
echo Select locations and click "Find Path"
echo.

set "BASEDIR=%~dp0"
set "VENV_PYW=%BASEDIR%.venv\Scripts\pythonw.exe"

cd /d "%BASEDIR%"
if exist "%VENV_PYW%" (
	echo Using venv: %VENV_PYW%
	start "" "%VENV_PYW%" "%BASEDIR%gui\main_gui.py"
) else (
	echo Using system Python launcher
	start "" py "%BASEDIR%gui\main_gui.py"
)

echo.
echo GUI window opened!
echo Close this window after demo.
echo.
pause
endlocal
