class GestureDetector:
    def detect(self, fingers):
        # Light → ✋
        if fingers == [1,1,1,1,1]:
            return "Light"

        # Fan → ☝️
        elif fingers == [0,1,0,0,0]:
            return "Fan"

        # Pump → ✌️
        elif fingers == [0,1,1,0,0]:
            return "Pump"

        return "NULL"
