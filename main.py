import cv2
import time
import requests
from cvzone.HandTrackingModule import HandDetector

from gesture import GestureDetector
from commands import get_command

# ================= CONFIG =================
USE_FLASK = False        # 🔥 change to True when server is running
FLASK_URL = "http://127.0.0.1:5000/setfromgestures"

COOLDOWN = 1.2           # seconds
MAX_HANDS = 1

# ================= CAMERA =================
cap = cv2.VideoCapture(0)
time.sleep(2)

if not cap.isOpened():
    print("❌ Camera not opened")
    exit()

print("✅ Camera opened")

# ================= MODULES =================
detector = HandDetector(maxHands=MAX_HANDS, detectionCon=0.8)
gesture_detector = GestureDetector()

last_action = None
last_time = 0

print("✋ Show gesture | Press 'q' to quit")

# ================= MAIN LOOP =================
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
            and action != last_action
            and now - last_time > COOLDOWN
        ):
            cmd = get_command(action)

            print(f"🎯 ACTION: {action} → CMD: {cmd}")

            if USE_FLASK:
                try:
                    r = requests.get(f"{FLASK_URL}/{cmd}", timeout=2)
                    print("📡 Flask:", r.json())
                except:
                    print("❌ Flask server not reachable")

            last_action = action
            last_time = now

    else:
        last_action = None

    cv2.putText(
        img,
        f"Action: {action}",
        (30, 80),
        cv2.FONT_HERSHEY_SIMPLEX,
        2,
        (0,255,0) if action != "NULL" else (0,0,255),
        4
    )

    cv2.imshow("Hand Gesture Control", img)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
print("🛑 Camera closed")
