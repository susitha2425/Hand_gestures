# 🤖 Hand Gesture Controlled Home Automation

This project controls **Light, Fan, and Pump** using **hand gestures** detected through a webcam.
The detected gesture is converted into a **3-bit command** and sent to an **ESP32** via HTTP.

---

## ✋ Supported Gestures

| Gesture | Fingers | Action | Command |
|------|--------|--------|--------|
| Open Palm | 5 | Light toggle | `100` |
| One Finger | 1 | Fan toggle | `010` |
| Fist | 0 | Pump toggle | `001` |
| Others | — | NULL | No command |

---

## 🔁 Command Rules

Only **three commands are allowed**:



how to run:

1.pip install -r requirements.txt
2.python main.py
3.python flask_server.py
