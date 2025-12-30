# 🤖 Hand Gesture Controlled Home Automation

This project controls **Light, Fan, and Pump** using **hand gestures** detected through a webcam.
The detected gesture is converted into a **3-bit command**.
ESP32 integration is optional and can be added later.

---

## ✋ Supported Gestures

| Gesture | Fingers Pattern | Action | Command |
|------|----------------|--------|--------|
| ✋ Open Palm | [1,1,1,1,1] | Light toggle | 100 |
| ☝️ Index Finger | [0,1,0,0,0] | Fan toggle | 010 |
| ✌️ Two Fingers | [0,1,1,0,0] | Pump toggle | 001 |
| Others | Any other | NULL | No command |

---

## 🔁 Command Rules

Only **three commands are allowed**:

- `100` → Toggle Light only  
- `010` → Toggle Fan only  
- `001` → Toggle Pump only  

No other command is valid.

### Example
If current state is `024`  
- Gesture `100` → Light ON  
- Gesture `100` again → Light OFF  
- Fan & Pump remain unchanged

---

## 📁 Project Structure

