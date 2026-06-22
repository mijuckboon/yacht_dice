from unittest import TestCase

from domain.die import Die
from generators.manual_number_generator import ManualNumberGenerator
from generators.random_number_generator import RandomNumberGenerator


class TestDie(TestCase):
    """
    try:
        Die(RandomNumberGenerator(), 7)
        # 혹은 else 문 데신 여기 self.fail()을 넣어도 됨 (AssertionError 발생)
    except ValueError:
        pass
    else:
        self.fail("ValueError was not raised")
    """
    def test_Die_fail(self):
        with self.assertRaises(ValueError):
            Die(RandomNumberGenerator(), 7)

    def test_Die_success(self):
        die = Die(RandomNumberGenerator())
        self.assertEqual(die.pips, 1)
        self.assertFalse(die.is_keeping)

    def test_roll_manual(self):
        die = Die(ManualNumberGenerator(1))
        die.roll()

        self.assertEqual(die.pips, 1)

    def test_roll(self):
        die = Die(RandomNumberGenerator())
        die.roll()

        self.assertIn(die.pips, range(1, 7))

    """예외 없음 검증(거의 안씀)
    def test_roll_should_not_raise(self):
    try:
        Die(RandomNumberGenerator()).roll()
    except Exception as e:
        self.fail(f"Unexpected exception: {e}")
    """
    # 나중에 pytest를 쓰면 subTest를 활용한 parametrized test 사용 가능.
    # msg 인자: 실패 시 출력 메시지