#!/bin/bash
# upload.sh
# Uploads python files from a selected example to the ESP32 using mpremote.
# Supports Linux and macOS.

# Ensure we run from the project root
cd "$(dirname "$0")/.."

VENV_DIR=".venv"

echo "=========================================="
echo "  ESP32 MicroPython Uploader (macOS/Linux)"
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

source "$VENV_DIR/bin/activate"

# Check for mpremote inside venv
if ! command -v mpremote &> /dev/null; then
    echo "mpremote not found in venv. Installing via pip..."
    pip install mpremote
fi

if [ -z "$1" ]; then
    echo ""
    echo "Available examples:"
    ls -1d 0*
    echo ""
    read -p "Enter the folder name to upload (e.g., 01_servo_control): " TARGET_DIR
else
    TARGET_DIR="$1"
fi

if [ ! -d "$TARGET_DIR" ]; then
    echo "Error: Directory '$TARGET_DIR' not found."
    deactivate
    exit 1
fi

echo ""
echo "Connecting to ESP32 and uploading files from $TARGET_DIR..."
for f in "$TARGET_DIR"/*.py; do
    if [ -f "$f" ]; then
        FILENAME=$(basename "$f")
        echo "  -> Uploading $FILENAME..."
        sudo "$(which mpremote)" cp "$f" ":$FILENAME"
        if [ $? -ne 0 ]; then
            echo "Error: Failed to upload $FILENAME. Is the ESP32 connected?"
            deactivate
            exit 1
        fi
    fi
done

echo ""
echo "Upload complete! Soft resetting board to run code..."
sudo "$(which mpremote)" soft-reset

deactivate
echo "Done!"
