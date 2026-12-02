class Leg:
    def __init__(self, thigh, knee, shin, ankle, feet):
        self.thigh = thigh
        self.knee = knee
        self.shin = shin
        self.ankle = ankle
        self.feet = feet

    def __str__(self):
        return f"""
        Thigh: {self.thigh}
        Knee: {self.knee}
        Shin: {self.shin}
        Ankle: {self.ankle}
        Feet: {self.feet}
        """