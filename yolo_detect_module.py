"""
YOLO vegetable detection for Raspberry Pi.
Returns the highest-confidence supported vegetable above the configured threshold.
Requires: ultralytics, opencv-python, picamera2 (on Raspberry Pi).
"""
from pathlib import Path

MODEL_PATH = Path(__file__).with_name("best.pt")
CONFIDENCE_THRESHOLD = 0.80

def detect_vegetable(model_path=MODEL_PATH, conf_threshold=CONFIDENCE_THRESHOLD,
                     camera_index=None, show_window=True):
    """
    Capture frames and return a class name once a valid detection is found.
    Press q in the OpenCV window to cancel. Returns None if cancelled.

    On Raspberry Pi, Picamera2 is used. On a computer with a USB webcam,
    camera_index=0 can be supplied (requires OpenCV camera support).
    """
    import cv2
    from ultralytics import YOLO

    model_path = Path(model_path)
    if not model_path.exists():
        raise FileNotFoundError(
            f"YOLO weights not found: {model_path}. Place your trained weights "
            "beside this file and name them best.pt, or pass model_path explicitly."
        )
    model = YOLO(str(model_path))

    picam2 = None
    cap = None
    try:
        if camera_index is None:
            try:
                from picamera2 import Picamera2
                picam2 = Picamera2()
                config = picam2.create_preview_configuration(
                    main={"size": (640, 480), "format": "RGB888"}
                )
                picam2.configure(config)
                picam2.start()
            except Exception as exc:
                raise RuntimeError(
                    "Could not initialize Raspberry Pi Camera with Picamera2. "
                    "Check camera connection and installation. For a USB webcam, "
                    "call detect_vegetable(camera_index=0)."
                ) from exc
        else:
            cap = cv2.VideoCapture(camera_index)
            if not cap.isOpened():
                raise RuntimeError(f"Could not open camera index {camera_index}")

        while True:
            if picam2 is not None:
                frame = picam2.capture_array()
                # Picamera2 RGB888 is RGB; OpenCV display expects BGR.
                frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)
            else:
                ok, frame = cap.read()
                if not ok:
                    raise RuntimeError("Camera frame could not be read")

            result = model.predict(frame, conf=conf_threshold, verbose=False)[0]
            best = None
            if result.boxes is not None:
                for box in result.boxes:
                    confidence = float(box.conf[0].item())
                    class_id = int(box.cls[0].item())
                    if confidence >= conf_threshold and (
                        best is None or confidence > best["confidence"]
                    ):
                        best = {
                            "name": str(model.names[class_id]),
                            "confidence": confidence,
                            "box": box.xyxy[0].tolist(),
                        }

            display = result.plot()
            if show_window:
                cv2.imshow("Vegetable Detection - press q to cancel", display)
                if cv2.waitKey(1) & 0xFF == ord("q"):
                    return None

            if best is not None:
                return best["name"]

    finally:
        if picam2 is not None:
            try:
                picam2.stop()
            finally:
                picam2.close()
        if cap is not None:
            cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    print("Detected:", detect_vegetable())
