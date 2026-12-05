class Hand():
    def __init__(self, palm, thumb, index_finger, middle_finger, ring_finger, little_finger):
        self.palm = palm
        self.thumb = thumb
        self.index_finger = index_finger
        self.middle_finger = middle_finger
        self.ring_finger = ring_finger
        self.little_finger = little_finger
    
    def __str__(self):
        return f"""
        Palm: {self.palm}
        Thumb: {self.thumb}
        Index Finger: {self.index_finger}
        Middle Finger: {self.middle_finger}
        Ring Finger: {self.ring_finger}
        Little Finger: {self.little_finger}
        """