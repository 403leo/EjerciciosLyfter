class Feet:
    def __init__(self, bridge, ankle, heel, toes):
        self.bridge = bridge
        self.ankle = ankle
        self.heel = heel
        self.toes = toes
    def __str__(self):
        return f"""
        Bridge: {self.bridge}
        Ankle: {self.ankle}
        Heel: {self.heel}
        Toes: {self.toes}
        """