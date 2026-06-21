from generators.number_generator import NumberGenerator
import random

class RandomNumberGenerator(NumberGenerator):

    def generate(self) -> int:
        return random.randint(1, 6)
