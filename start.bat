@echo off
setlocal
title Farm AI Production Launcher
color 0A

cd /d "%~dp0"

echo.
echo  ============================================
echo    FARM AI ^| Production Launch
echo  ============================================
echo.
echo   1. Building frontend bundle...
call npm run build
if errorlevel 1 (
  echo.
  echo  Frontend build failed. Fix the errors above and try again.
  pause
  exit /b 1
)

echo.
echo   2. Starting Farm AI server on:
echo      http://127.0.0.1:5000
echo.
echo   Open this URL in your browser after startup.
echo  ============================================
echo.

python run.py
