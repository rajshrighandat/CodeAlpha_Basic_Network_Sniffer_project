@echo off
REM Run the Basic Network Sniffer on Windows.
where python >nul 2>&1
if %ERRORLEVEL% equ 0 (
    set PYTHON_EXEC=python
) else (
    set PYTHON_EXEC=%LOCALAPPDATA%\Programs\Python\Python312\python.exe
)

if not exist "%PYTHON_EXEC%" (
    echo Python executable not found.
    echo Please install Python 3.8+ and add it to PATH.
    pause
    exit /b 1
)

"%PYTHON_EXEC%" network_sniffer.py
pause
