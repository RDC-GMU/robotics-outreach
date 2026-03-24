#!/bin/bash
# install.sh
# Downloads MicroPython firmware and flashes it onto an ESP32 WROOM board.
# Supports Linux and macOS.

FIRMWARE_VERSION="v1.27.0"
FIRMWARE_FILE="ESP32_GENERIC-20251209-${FIRMWARE_VERSION}.bin"
FIRMWARE_URL="https://micropython.org/resources/firmware/${FIRMWARE_FILE}"
VENV_DIR=".venv"

echo "=========================================="
echo "  ESP32 MicroPython Installer (macOS/Linux)"
echo "=========================================="

# Check for python3
if ! command -v python3 &> /dev/null; then
    echo "Error: python3 is not installed. Please install Python 3."
    exit 1
fi

# Create and activate virtual environment
if [ ! -d "$VENV_DIR" ]; then
    echo "Creating Python virtual environment in $VENV_DIR..."
    python3 -m venv "$VENV_DIR"
fi

echo "Activating virtual environment..."
source "$VENV_DIR/bin/activate"

# Check for esptool inside venv
if ! command -v esptool.py &> /dev/null; then
    echo "esptool.py not found in venv. Installing via pip..."
    pip install esptool
fi

# Download firmware if not present
if [ ! -f "$FIRMWARE_FILE" ]; then
    echo "Downloading MicroPython firmware ${FIRMWARE_VERSION}..."
    if command -v curl &> /dev/null; then
        curl -O "$FIRMWARE_URL"
    elif command -v wget &> /dev/null; then
        wget "$FIRMWARE_URL"
    else
        echo "Error: curl or wget is required to download the firmware."
        deactivate
        exit 1
    fi
else
    echo "Firmware already downloaded: $FIRMWARE_FILE"
fi

# Prompt for port
echo ""
echo "Please connect your ESP32 board."
echo "Typical port names:"
echo "  Linux: /dev/ttyUSB0 or /dev/ttyACM0"
echo "  macOS: /dev/cu.usbserial-0001 or /dev/cu.SLAB_USBtoUART"
echo ""
read -p "Enter the serial port for your ESP32: " PORT

if [ -z "$PORT" ]; then
    echo "No port entered. Exiting."
    deactivate
    exit 1
fi

echo "Erasing flash on $PORT..."
sudo "$(which esptool.py)" --port "$PORT" erase_flash

if [ $? -ne 0 ]; then
    echo "Error: Failed to erase flash. Please check the port and try again."
    deactivate
    exit 1
fi

echo "Flashing MicroPython to $PORT..."
sudo "$(which esptool.py)" --port "$PORT" --baud 460800 write_flash 0x1000 "$FIRMWARE_FILE"

if [ $? -eq 0 ]; then
    echo ""
    echo "=========================================="
    echo "  Success! MicroPython is installed."
    echo "=========================================="
    echo "You can now connect to your board using Thonny or mpremote."
else
    echo "Error: Flashing failed."
fi

# Deactivate the virtual environment
deactivate
