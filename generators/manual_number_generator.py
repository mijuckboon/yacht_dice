from generators.number_generator import NumberGenerator


class ManualNumberGenerator(NumberGenerator):
    def __init__(self, pips: int):
        self.pips = pips

    def generate(self) -> int:
        return self.pips
