from Feet import Feet
from Leg import Leg
from Hand import Hand
from Arm import Arm
from Trunk import Trunk
from Head import Head

class Human:
    def __init__(self):
        pass

right_feet = Feet("bridge", "ankle", "heel", "toes")
right_leg = Leg("thigh", "knee", "shin", "ankle", right_feet)
left_feet = Feet("bridge", "ankle", "heel", "toes")
left_leg = Leg("thigh", "knee", "shin", "ankle", left_feet)
right_hand = Hand("palm", "thumb", "index_finger", "middle_finger", "ring_finger", "little_finger")
right_arm = Arm("shoulder", "upper_arm", "elbow", "forearm", "wrist", right_hand)
left_hand = Hand("palm", "thumb", "index_finger", "middle_finger", "ring_finger", "little_finger")
left_arm = Arm("shoulder", "upper_arm", "elbow", "forearm", "wrist", left_hand)
trunk = Trunk("chest", "abdomen", "back", "pelvis", right_arm, left_arm)
head = Head("skull", "face", "eyes", "ears", "nose", "mouth")

# Shoiw the human body parts
print("Right Feet:")
print(right_feet)
print("Right Leg:")
print(right_leg)
print("Left Feet:")
print(left_feet)
print("Left Leg:")
print(left_leg)
print("Right Hand:")
print(right_hand)
print("Right Arm:")
print(right_arm)
print("Left Hand:")
print(left_hand)
print("Left Arm:")
print(left_arm)
print("Trunk:")
print(trunk)
print("Head:")
print(head)
