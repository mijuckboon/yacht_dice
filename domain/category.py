from enum import Enum

class Category(Enum):
    ACES = "aces"
    DEUCES = "deuces"
    THREES = "threes"
    FOURS = "fours"
    FIVES = "fives"
    SIXES = "sixes"

    CHOICE = "choice"
    FOUR_OF_A_KIND = "four_of_a_kind"
    FULL_HOUSE = "full_house"
    SMALL_STRAIGHT = "small_straight"
    LARGE_STRAIGHT = "large_straight"
    YACHT = "yacht"

ABOVE_CATEGORIES = [
    Category.ACES, Category.DEUCES, Category.THREES,
    Category.FOURS, Category.FIVES, Category.SIXES
]