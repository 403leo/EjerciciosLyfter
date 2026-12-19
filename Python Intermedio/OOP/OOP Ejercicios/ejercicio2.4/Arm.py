class Arm:
    def __init__(self, shoulder, upper_arm, elbow, forearm, wrist, hand):
        self.shoulder = shoulder
        self.upper_arm = upper_arm
        self.elbow = elbow
        self.forearm = forearm
        self.wrist = wrist
        self.hand = hand

    def __str__(self):
        return f"""
        Shoulder: {self.shoulder}
        Upper Arm: {self.upper_arm}
        Elbow: {self.elbow}
        Forearm: {self.forearm}
        Wrist: {self.wrist}
        Hand: {self.hand}
        """