@echo off
setlocal
python "%~dp0install.py" %*
if errorlevel 1 (
  echo.
  echo Install failed. Make sure Python 3 is installed and available as python.
  exit /b 1
)
endlocal
