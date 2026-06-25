from domain.die import Die


class Dice:
    NUMBER_OF_DICE = 5

    def __init__(self, dice: list[Die]):
        self.dice = dice.copy()
        self._validate()

    def roll(self):
        for die in self.dice:
            if not die.is_keeping:
                die.roll()

    def all_pips(self) -> list[int]:
        return [die.pips for die in self.dice]

    def _validate(self):
        dice = self.dice
        if len(dice) != Dice.NUMBER_OF_DICE:
            raise ValueError(
                f"Dice must contain {Dice.NUMBER_OF_DICE} dice"
            )

        for die in dice:
            if not isinstance(die, Die):
                raise TypeError(
                    "Every element must be a Die instance"
                )