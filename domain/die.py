class Die:
    MIN_PIPS = 1
    MAX_PIPS = 6

    def __init__(self, pips: int, is_keeping: bool=False):
        self._validate(pips)

        self.pips = pips
        self.is_keeping = is_keeping

    def roll(self):
        pass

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
