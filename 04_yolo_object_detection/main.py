import cv2
from ultralytics import YOLO

def main():
    print("Initializing YOLOv8 Nano model...")
    # Load a pre-trained YOLOv8 Nano model.
    # It will be downloaded automatically the first time if not found.
    model = YOLO("yolov8n.pt")

    print("Opening USB webcam...")
    # 0 is usually the built-in laptop camera or the first connected USB webcam.
    # Change to 1 or 2 if you have multiple cameras.
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("Error: Could not open the webcam. Please ensure it is connected.")
        return

    print("\n[READY] Camera feed active. Press 'q' to quit.")

    try:
        while True:
            # Capture frame-by-frame
            success, frame = cap.read()
            if not success:
                print("Error: Failed to grab frame from camera.")
                break

            # Run YOLOv8 inference on the frame
            # stream=True is recommended for video to improve performance and avoid memory leaks
            results = model(frame, stream=True)

            # Process results
            annotated_frame = frame
            for r in results:
                # Plot the bounding boxes and labels on the frame
                annotated_frame = r.plot()

            # Display the resulting frame
            cv2.imshow('YOLOv8 Real-Time Object Detection', annotated_frame)

            # Wait 1ms for a key press. If 'q' is pressed, exit the loop.
            if cv2.waitKey(1) & 0xFF == ord('q'):
                print("Quitting...")
                break

    except KeyboardInterrupt:
        print("\nManually interrupted.")
    finally:
        # When everything is done, release the capture and destroy windows
        cap.release()
        cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
