from domain.die import Die
from generators.number_generator import NumberGenerator


class Dice:
    NUMBER_OF_DICE = 5

    def __init__(self, generator: NumberGenerator):
        self.dice = [Die(generator.generate()) for _ in range(Dice.NUMBER_OF_DICE)]