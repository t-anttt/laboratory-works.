import unittest
from decimal import Decimal
from currency_bot import CurrencyBot, State


class TestCurrencyBot(unittest.TestCase):
    def setUp(self):
        self.bot = CurrencyBot()

    def test_exactly_three_states(self):
        self.assertEqual(len(State), 3)

    def test_initial_state(self):
        self.assertEqual(self.bot.get_state("1"), State.CHOOSE_PAIR)

    def test_start_initializes(self):
        reply = self.bot.handle("1", "/start")
        self.assertIn("Выберите пару валют", reply)
        self.assertEqual(self.bot.get_state("1"), State.CHOOSE_PAIR)

    def test_pair_advances_to_amount(self):
        self.bot.handle("1", "1")
        self.assertEqual(self.bot.get_state("1"), State.ENTER_AMOUNT)

    def test_pair_by_name(self):
        self.bot.handle("1", "USD → EUR")
        self.assertEqual(self.bot.get_state("1"), State.ENTER_AMOUNT)

    def test_pair_by_slash(self):
        self.bot.handle("1", "EUR/RUB")
        self.assertEqual(self.bot.get_state("1"), State.ENTER_AMOUNT)

    def test_invalid_pair_does_not_change_state(self):
        self.assertIn("не распознана", self.bot.handle("1", "JPY GBP"))
        self.assertEqual(self.bot.get_state("1"), State.CHOOSE_PAIR)

    def test_amount_computation(self):
        self.bot.handle("1", "1")
        reply = self.bot.handle("1", "10")
        self.assertIn("9.20 EUR", reply)
        self.assertEqual(self.bot.get_state("1"), State.SHOW_RESULT)

    def test_comma_amount(self):
        self.bot.handle("1", "1")
        self.assertIn("5.06 EUR", self.bot.handle("1", "5,5"))

    def test_zero_amount_rejected(self):
        self.bot.handle("1", "1")
        self.assertIn("Неверная сумма", self.bot.handle("1", "0"))
        self.assertEqual(self.bot.get_state("1"), State.ENTER_AMOUNT)

    def test_negative_amount_rejected(self):
        self.bot.handle("1", "1")
        self.assertIn("Неверная сумма", self.bot.handle("1", "-2"))
        self.assertEqual(self.bot.get_state("1"), State.ENTER_AMOUNT)

    def test_non_numeric_amount_rejected(self):
        self.bot.handle("1", "1")
        self.assertIn("Неверная сумма", self.bot.handle("1", "abc"))
        self.assertEqual(self.bot.get_state("1"), State.ENTER_AMOUNT)

    def test_nan_and_inf_rejected(self):
        self.bot.handle("1", "1")
        for value in ("NaN", "Infinity", "-Infinity"):
            self.assertIn("Неверная сумма", self.bot.handle("1", value))
            self.assertEqual(self.bot.get_state("1"), State.ENTER_AMOUNT)

    def test_large_amount_rejected(self):
        self.bot.handle("1", "2")
        self.assertIn("Неверная сумма", self.bot.handle("1", "1e1000"))

    def test_eur_rub_rate(self):
        self.bot.handle("1", "2")
        self.assertIn("300.00 RUB", self.bot.handle("1", "3"))

    def test_s3_unknown_message(self):
        self.bot.handle("1", "1")
        self.bot.handle("1", "10")
        self.assertIn("Ожидаю", self.bot.handle("1", "случайный текст"))
        self.assertEqual(self.bot.get_state("1"), State.SHOW_RESULT)

    def test_repeat_same_pair(self):
        self.bot.handle("1", "1")
        self.bot.handle("1", "10")
        self.bot.handle("1", "ещё раз")
        self.assertEqual(self.bot.get_state("1"), State.ENTER_AMOUNT)
        self.assertIn("4.60 EUR", self.bot.handle("1", "5"))

    def test_change_pair(self):
        self.bot.handle("1", "1")
        self.bot.handle("1", "10")
        self.bot.handle("1", "другая пара")
        self.assertEqual(self.bot.get_state("1"), State.CHOOSE_PAIR)
        self.bot.handle("1", "2")
        self.assertIn("200.00 RUB", self.bot.handle("1", "2"))

    def test_start_resets_from_s2(self):
        self.bot.handle("1", "1")
        self.bot.handle("1", "/start")
        self.assertEqual(self.bot.get_state("1"), State.CHOOSE_PAIR)
        self.assertIsNone(self.bot.sessions["1"].pair_id)

    def test_start_resets_from_s3(self):
        self.bot.handle("1", "1")
        self.bot.handle("1", "10")
        self.bot.handle("1", "/start")
        self.assertEqual(self.bot.get_state("1"), State.CHOOSE_PAIR)
        self.assertIsNone(self.bot.sessions["1"].last_result)

    def test_help_preserves_state(self):
        self.bot.handle("1", "1")
        self.assertIn("Помощь", self.bot.handle("1", "/help"))
        self.assertEqual(self.bot.get_state("1"), State.ENTER_AMOUNT)

    def test_isolation_for_different_users(self):
        self.bot.handle("userA", "1")
        self.assertEqual(self.bot.get_state("userA"), State.ENTER_AMOUNT)
        self.assertEqual(self.bot.get_state("userB"), State.CHOOSE_PAIR)
        self.bot.handle("userB", "2")
        self.bot.handle("userA", "10")
        self.assertEqual(self.bot.get_state("userA"), State.SHOW_RESULT)
        self.assertEqual(self.bot.get_state("userB"), State.ENTER_AMOUNT)
        self.bot.handle("userB", "/start")
        self.assertEqual(self.bot.get_state("userA"), State.SHOW_RESULT)

    def test_amount_rounding_half_up(self):
        self.bot.handle("1", "1")
        self.assertIn("0.05 EUR", self.bot.handle("1", "0.05"))

    def test_float_range_or_large_exponent(self):
        self.bot.handle("1", "1")
        self.assertIn("Неверная сумма", self.bot.handle("1", "1000000001"))

    def test_reset_after_switch(self):
        self.bot.handle("a", "1")
        self.bot.handle("a", "5")
        self.bot.handle("a", "другая")
        self.assertIsNone(self.bot.sessions["a"].pair_id)


if __name__ == "__main__":
    unittest.main()
