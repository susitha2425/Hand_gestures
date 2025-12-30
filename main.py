import cv2
import time
import requests
from cvzone.HandTrackingModule import HandDetector

from gesture import GestureDetector
from commands import get_command

FLASK_URL = "http://127.0.0.1:5000/gesture"

cap = cv2.VideoCapture(0)
time.sleep(2)

if not cap.isOpened():
    print("❌ Camera not opened")
    exit()

print("✅ Camera opened")

detector = HandDetector(maxHands=1, detectionCon=0.8)
gesture_detector = GestureDetector()

last_sent_action = None
COOLDOWN = 1.5
last_time = 0

while True:
    success, img = cap.read()
    if not success:
        continue

    hands, img = detector.findHands(img, draw=False)
    action = "NULL"

    if hands:
        fingers = detector.fingersUp(hands[0])
        action = gesture_detector.detect(fingers)

        now = time.time()

        if (
            action != "NULL"
            and action != last_sent_action
            and now - last_time > COOLDOWN
        ):
            cmd = get_command(action)

            if cmd:
                print(f"🎯 ACTION: {action} → CMD: {cmd}")
                try:
                    r = requests.get(f"{FLASK_URL}/{cmd}", timeout=2)
                    print("📡 Flask response:", r.json())
                except:
                    print("❌ Flask server not reachable")

                last_sent_action = action
                last_time = now

    else:
        last_sent_action = None

    cv2.putText(
        img,
        f"Action: {action}",
        (30, 80),
        cv2.FONT_HERSHEY_SIMPLEX,
        2,
        (0, 255, 0) if action != "NULL" else (0, 0, 255),
        4
    )

    cv2.imshow("Gesture Control", img)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
