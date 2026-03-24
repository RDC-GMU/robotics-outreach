# 04 - AI Object Detection (YOLO)

This example demonstrates how to perform **real-time object detection** using a USB webcam or built-in laptop camera. 

*Note: This specific example runs entirely on your computer and does NOT require an ESP32.* It's a great stepping stone for understanding how AI vision can eventually be integrated with robotics (e.g., having a robot turn to face a detected person).

## How it works
This code uses [Ultralytics YOLOv8](https://github.com/ultralytics/ultralytics) (You Only Look Once), a state-of-the-art, real-time object detection system.
- It grabs frames from your webcam.
- It passes each frame through the YOLO neural network to find objects.
- It draws bounding boxes and labels around detected items (people, chairs, cell phones, etc.) and displays the live feed on your screen.

## Prerequisites

1.  A computer running Windows, macOS, or Linux.
2.  A connected USB webcam or built-in laptop camera.
3.  Python 3 installed.

## Installation

You need to install the required Python libraries for this project.

1. Open your terminal or command prompt.
2. Navigate to this directory (`04_yolo_object_detection`).
3. Run the following command to install the dependencies (`opencv-python` and `ultralytics`):

```bash
pip install -r requirements.txt
```

*(Note: The first time you run the code, it will automatically download the YOLOv8 Nano model weights (`yolov8n.pt`), which is about 6MB).*

## Running the Example

Start the object detector by running the script:

```bash
python main.py
```

A window should pop up showing your webcam feed with colored boxes drawn around recognized objects!

**Controls:**
- Make sure the video window is selected, and press the **`q`** key on your keyboard to quit the application.

## Troubleshooting
- **Cannot open webcam:** Ensure your webcam isn't currently being used by another application (like Zoom or Teams). If you have multiple cameras connected, you may need to change `cv2.VideoCapture(0)` to `cv2.VideoCapture(1)` in the `main.py` file.
