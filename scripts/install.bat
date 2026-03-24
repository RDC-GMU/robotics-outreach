@echo off
REM install.bat
REM Downloads MicroPython firmware and flashes it onto an ESP32 WROOM board.
REM Supports Windows.

SET FIRMWARE_VERSION=v1.27.0
SET FIRMWARE_FILE=ESP32_GENERIC-20251209-%FIRMWARE_VERSION%.bin
SET FIRMWARE_URL=https://micropython.org/resources/firmware/%FIRMWARE_FILE%
SET VENV_DIR=.venv

echo ==========================================
echo   ESP32 MicroPython Installer (Windows)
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

echo Activating virtual environment...
call "%VENV_DIR%\Scripts\activate.bat"

REM Check for esptool inside venv
esptool.py version >nul 2>&1
IF %ERRORLEVEL% NEQ 0 (
    echo esptool.py not found in venv. Installing via pip...
    pip install esptool
)

REM Download firmware if not present
IF NOT EXIST "%FIRMWARE_FILE%" (
    echo Downloading MicroPython firmware %FIRMWARE_VERSION%...
    powershell -Command "Invoke-WebRequest -Uri %FIRMWARE_URL% -OutFile %FIRMWARE_FILE%"
) ELSE (
    echo Firmware already downloaded: %FIRMWARE_FILE%
)

REM Prompt for port
echo.
echo Please connect your ESP32 board.
echo Typical port names: COM3, COM4, COM8, etc.
echo.
set /p PORT="Enter the COM port for your ESP32 (e.g., COM3): "

IF "%PORT%"=="" (
    echo No port entered. Exiting.
    call "%VENV_DIR%\Scripts\deactivate.bat"
    pause
    exit /b 1
)

echo Erasing flash on %PORT%...
esptool.py --port %PORT% erase_flash

IF %ERRORLEVEL% NEQ 0 (
    echo Error: Failed to erase flash. Please check the port and try again.
    call "%VENV_DIR%\Scripts\deactivate.bat"
    pause
    exit /b 1
)

echo Flashing MicroPython to %PORT%...
esptool.py --port %PORT% --baud 460800 write_flash 0x1000 "%FIRMWARE_FILE%"

IF %ERRORLEVEL% EQU 0 (
    echo.
    echo ==========================================
    echo   Success! MicroPython is installed.
    echo ==========================================
    echo You can now connect to your board using Thonny or mpremote.
) ELSE (
    echo Error: Flashing failed.
)

REM Deactivate the virtual environment
call "%VENV_DIR%\Scripts\deactivate.bat"

pause
