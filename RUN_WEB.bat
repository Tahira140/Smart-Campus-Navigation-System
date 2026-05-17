@echo off
setlocal
echo ============================================
echo Starting Smart Campus Navigation Web App
echo ============================================
echo.

set "BASEDIR=%~dp0"
set "VENV_PY=%BASEDIR%.venv\Scripts\python.exe"

cd /d "%BASEDIR%"
if exist "%VENV_PY%" (
	echo Using venv: %VENV_PY%
	"%VENV_PY%" -m pip install flask --quiet
	echo.
	echo Starting web server...
	echo.
	echo Open browser and go to: http://localhost:5000
	echo.
	echo Press Ctrl+C to stop the server
	echo ============================================
	echo.
	"%VENV_PY%" "%BASEDIR%app.py"
) else (
	echo Using system Python launcher
	py -m pip install flask --quiet
	echo.
	echo Starting web server...
	echo.
	echo Open browser and go to: http://localhost:5000
	echo.
	echo Press Ctrl+C to stop the server
	echo ============================================
	echo.
	py "%BASEDIR%app.py"
)

pause
endlocal
