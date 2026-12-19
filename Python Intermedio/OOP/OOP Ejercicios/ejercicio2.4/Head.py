class Head:
    def __init__(self, skull, face, eyes, ears, nose, mouth):
        self.skull = skull
        self.face = face
        self.eyes = eyes
        self.ears = ears
        self.nose = nose
        self.mouth = mouth

    def __str__(self):
        return f"""
        Skull: {self.skull}
        Face: {self.face}
        Eyes: {self.eyes}
        Ears: {self.ears}
        Nose: {self.nose}
        Mouth: {self.mouth}
        """