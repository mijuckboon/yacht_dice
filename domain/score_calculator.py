from domain.category import Category
from domain.dice import Dice


class ScoreCalculator:

    ABOVE_CATEGORIES_VALUES = {
        Category.ACES: 1,
        Category.DEUCES: 2,
        Category.THREES: 3,
        Category.FOURS: 4,
        Category.FIVES: 5,
        Category.SIXES: 6,
    }

    def calculate(self, category: Category, dice: Dice) -> int:
        all_pips = dice.all_pips()
        counter = self._count_pips(all_pips)
        total = sum(all_pips)

        if category in self.ABOVE_CATEGORIES_VALUES:
            category_value = self.ABOVE_CATEGORIES_VALUES[category]
            return counter[category_value] * category_value

        match category:
            case Category.CHOICE:
                return total
            case Category.FOUR_OF_A_KIND:
                return total if max(counter.values()) >= 4 else 0
            case Category.FULL_HOUSE:
                values = set(counter.values())
                return total if (values == {2, 3} or values == {5}) else 0
            case Category.SMALL_STRAIGHT:
                pips_set = set(all_pips)
                small_straights = [set(range(1,5)), set(range(2,6)), set(range(3,7))]
                return 15 if any(ss.issubset(pips_set) for ss in small_straights) else 0
            case Category.LARGE_STRAIGHT:
                pips_set = set(all_pips)
                large_straights = [set(range(1, 6)), set(range(2, 7))]
                return 30 if any(ss.issubset(pips_set) for ss in large_straights) else 0
            case Category.YACHT:
                return 50 if max(counter.values()) == 5 else 0

    def calculate_all(self, dice: Dice) -> dict[Category, int]:
        return {category: self.calculate(category, dice) for category in Category}

    @staticmethod
    def _count_pips(all_pips: list[int]) -> dict[int, int]:
        counter = {idx: 0 for idx in range(1, 7)}
        for pips in all_pips:
            counter[pips] += 1
        return counter