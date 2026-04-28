@echo off
setlocal
title Farm AI – Installing Dependencies
color 0A

cd /d "%~dp0"

echo.
echo  ============================================
echo    FARM AI  -  Installing Dependencies
echo  ============================================
echo.

echo  [1/3] Upgrading pip...
python -m pip install --upgrade pip --quiet

echo  [2/3] Installing Python packages...
pip install -r backend\requirements.txt --upgrade

echo.
echo  [3/3] Installing Node.js packages...
cd /d "%~dp0frontend"
call npm install

echo.
echo  ============================================
echo   Setup complete!
echo.
echo   Run start.bat to launch the application.
echo  ============================================
echo.
pause
