from generators.number_generator import NumberGenerator


class Die:
    MIN_PIPS = 1
    MAX_PIPS = 6

    def __init__(self, generator: NumberGenerator, pips: int=1, is_keeping: bool=False):
        self._validate(pips)

        self.generator = generator
        self.pips = pips
        self.is_keeping = is_keeping

    def roll(self):
        generator = self.generator
        new_pips = generator.generate()
        self._validate(new_pips)
        self.pips = new_pips

    def keep(self):
        self.is_keeping = True

    def discard(self):
        self.is_keeping = False

    @staticmethod
    def _validate(pips):
        if not isinstance(pips, int):
            raise TypeError("pips should be an integer")

        if not Die.MIN_PIPS <= pips <= Die.MAX_PIPS:
            raise ValueError("pips should be between 1 and 6")
