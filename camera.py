#import cv2 as cv

#feed=cv.VideoCapture(0)

"""Pick a video source and show it in a window.

Install:  pip install opencv-python
Run:      python video_viewer.py
"""
import cv2

WINDOW = "Video (press Q to quit)"


def find_cameras(limit=5):
    """Return the camera indexes that can be opened."""
    found = []
    for index in range(limit):
        cap = cv2.VideoCapture(index)
        if cap.isOpened():
            found.append(index)
        cap.release()
    return found


def choose_source():
    cameras = find_cameras()
    print("\nAvailable cameras:", cameras or "none found")
    choice = input("Enter a camera number, video file path or stream URL: ").strip()
    return int(choice) if choice.isdigit() else choice.strip("\"'")


def show(source):
    cap = cv2.VideoCapture(source)
    if not cap.isOpened():
        print(f"Couldn't open: {source}")
        return

    # Play files at their own frame rate; live sources set their own pace.
    fps = cap.get(cv2.CAP_PROP_FPS)
    is_file = cap.get(cv2.CAP_PROP_FRAME_COUNT) > 0
    delay = int(1000 / fps) if is_file and fps > 0 else 1

    cv2.namedWindow(WINDOW, cv2.WINDOW_NORMAL)
    while True:
        ok, frame = cap.read()
        if not ok:
            print("Video ended or the source disconnected.")
            break
        cv2.imshow(WINDOW, frame)
        if cv2.waitKey(delay) & 0xFF == ord("q"):
            break
        if cv2.getWindowProperty(WINDOW, cv2.WND_PROP_VISIBLE) < 1:
            break  # window was closed

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    show(choose_source())