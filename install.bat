@echo off
REM Basic Network Sniffer - Windows setup script

echo ========================================
echo Basic Network Sniffer - Setup Script
echo ========================================
echo.

echo [1/4] Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not installed or not in PATH!
    echo Please install Python 3.8+ from https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation
    pause
    exit /b 1
)
echo [OK] Python found!

echo.
echo [2/4] Installing required packages...
pip install -r requirements.txt
if errorlevel 1 (
    echo [ERROR] Failed to install packages
    pause
    exit /b 1
)
echo [OK] Packages installed!

echo.
echo [3/4] Checking Npcap installation...
reg query "HKLM\SOFTWARE\Npcap" >nul 2>&1
if errorlevel 1 (
    echo [WARNING] Npcap not found!
    echo Please download and install Npcap from: https://npcap.com
    echo IMPORTANT: Enable "WinPcap API-compatible Mode" during installation
    echo.
    echo Press any key to open download page...
    pause >nul
    start https://npcap.com
) else (
    echo [OK] Npcap found!
)

echo.
echo [4/4] Setup complete!
echo.
echo ========================================
echo To run the sniffer:
echo 1. Close this window
echo 2. Right-click on run.bat and select "Run as Administrator"
echo ========================================
echo.
pause
