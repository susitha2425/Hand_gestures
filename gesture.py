import time

HOLD_TIME = 0.8

class GestureDetector:
    def __init__(self):
        self.prev_action = "NULL"
        self.start_time = None
        self.final_action = "NULL"

    def detect(self, fingers):
        count = fingers.count(1)

        if count == 5:
            action = "Light"
        elif count == 1:
            action = "Fan"
        elif count == 0:
            action = "Pump"
        else:
            action = "NULL"

        if action == self.prev_action:
            if self.start_time and time.time() - self.start_time >= HOLD_TIME:
                self.final_action = action
        else:
            self.prev_action = action
            self.start_time = time.time()

        return self.final_action
