class Trunk:
    def __init__(self, chest, abdomen, back, pelvis, right_arm, left_arm):
        self.chest = chest
        self.abdomen = abdomen
        self.back = back
        self.pelvis = pelvis
        self.right_arm = right_arm
        self.left_arm = left_arm

    def __str__(self):
        return f"""
        Chest: {self.chest}
        Abdomen: {self.abdomen}
        Back: {self.back}
        Pelvis: {self.pelvis}
        Right Arm: {self.right_arm}
        Left Arm: {self.left_arm}
        """