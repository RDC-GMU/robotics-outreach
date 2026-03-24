@echo off
REM upload.bat
REM Uploads python files from a selected example to the ESP32 using mpremote.
REM Supports Windows.

REM Ensure we run from the project root
cd /d "%~dp0\.."

SET VENV_DIR=.venv

echo ==========================================
echo   ESP32 MicroPython Uploader (Windows)
echo ==========================================

REM Check for python
python --version >nul 2>&1
IF %ERRORLEVEL% NEQ 0 (
    echo Error: Python is not installed. Please install Python 3.
    pause
    exit /b 1
)

REM Create and activate virtual environment
IF NOT EXIST "%VENV_DIR%" (
    echo Creating Python virtual environment in %VENV_DIR%...
    python -m venv "%VENV_DIR%"
)

call "%VENV_DIR%\Scripts\activate.bat"

REM Check for mpremote inside venv
mpremote --version >nul 2>&1
IF %ERRORLEVEL% NEQ 0 (
    echo mpremote not found in venv. Installing via pip...
    pip install mpremote
)

IF "%~1"=="" (
    echo.
    echo Available examples:
    dir /b /ad 0*
    echo.
    set /p TARGET_DIR="Enter the folder name to upload (e.g., 01_servo_control): "
) ELSE (
    SET TARGET_DIR=%~1
)

IF NOT EXIST "%TARGET_DIR%\" (
    echo Error: Directory '%TARGET_DIR%' not found.
    call "%VENV_DIR%\Scripts\deactivate.bat"
    pause
    exit /b 1
)

echo.
echo Connecting to ESP32 and uploading files from %TARGET_DIR%...
for %%f in ("%TARGET_DIR%\*.py") do (
    echo   -^> Uploading %%~nxf...
    mpremote cp "%%f" :%%~nxf
    IF %ERRORLEVEL% NEQ 0 (
        echo Error: Failed to upload %%~nxf. Is the ESP32 connected?
        call "%VENV_DIR%\Scripts\deactivate.bat"
        pause
        exit /b 1
    )
)

echo.
echo Upload complete! Soft resetting board to run code...
mpremote soft-reset

REM Deactivate the virtual environment
call "%VENV_DIR%\Scripts\deactivate.bat"

echo Done!
pause
