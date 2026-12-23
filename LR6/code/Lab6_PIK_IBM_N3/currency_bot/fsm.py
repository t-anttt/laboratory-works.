"""Независимый от интерфейса автомат конвертера валют: ровно три состояния.

Курсы в этом учебном примере фиксированные и НЕ являются рыночными котировками.
"""

from dataclasses import dataclass
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from enum import Enum, auto
from typing import Dict, Optional, Tuple


class State(Enum):
    """Три состояния автомата, описанные в задании варианта 3."""

    CHOOSE_PAIR = auto()  # S1: выбрать валютную пару
    ENTER_AMOUNT = auto()  # S2: ввести сумму
    SHOW_RESULT = auto()  # S3: прочитать результат и выбрать дальнейшее действие


# Фиксированные учебные значения, не подключены к бирже / банку / API.
PAIRS: Dict[str, Tuple[str, str, Decimal]] = {
    "1": ("USD", "EUR", Decimal("0.92")),
    "2": ("EUR", "RUB", Decimal("100")),
    "3": ("EUR", "USD", Decimal("1.086956521739130434782608696")),
    "4": ("USD", "RUB", Decimal("92")),
}


@dataclass
class Session:
    state: State = State.CHOOSE_PAIR
    pair_id: Optional[str] = None
    last_amount: Optional[Decimal] = None
    last_result: Optional[Decimal] = None


class CurrencyBot:
    """Хранит индивидуальные состояния в словаре user_id -> Session."""

    def __init__(self) -> None:
        self.sessions: Dict[str, Session] = {}

    def get_state(self, user_id: str) -> State:
        """Удобно для автотестов: не изменяет состояние пользователя."""
        session = self.sessions.get(str(user_id))
        return session.state if session is not None else State.CHOOSE_PAIR

    @staticmethod
    def pairs_prompt() -> str:
        return (
            "Выберите пару валют:\n"
            "1 — USD → EUR\n"
            "2 — EUR → RUB\n"
            "3 — EUR → USD\n"
            "4 — USD → RUB\n"
            "Введите номер 1–4 (или, например, USD EUR)."
        )

    @staticmethod
    def help_text() -> str:
        return (
            "Помощь: /start — начать заново; /help — показать справку.\n"
            "S1: выберите валютную пару (1–4).\n"
            "S2: введите положительную сумму (например, 10.50).\n"
            "S3: напишите «ещё раз» для той же пары или «другая пара».\n"
            "Это учебный конвертер: курсы зафиксированы и не обновляются онлайн."
        )

    @staticmethod
    def _parse_pair(message: str) -> Optional[str]:
        if message in PAIRS:
            return message
        normalized = (
            message.upper()
            .replace("→", " ")
            .replace("->", " ")
            .replace("/", " ")
        )
        parts = normalized.split()
        if len(parts) != 2:
            return None
        for key, (src, dst, _) in PAIRS.items():
            if parts == [src, dst]:
                return key
        return None

    @staticmethod
    def _parse_amount(message: str) -> Optional[Decimal]:
        # Разрешаем привычную русскую запятую, но запрещаем NaN, бесконечность,
        # суммы <= 0 и чрезмерно большие значения для разумного примера.
        try:
            amount = Decimal(message.replace(",", "."))
        except InvalidOperation:
            return None
        if not amount.is_finite() or not (Decimal("0") < amount <= Decimal("1000000000")):
            return None
        return amount

    def handle(self, user_id: str, text: str) -> str:
        """Обрабатывает одно сообщение: (пользователь, текст) -> ответ.

        Неожиданный ввод сохраняет состояние пользователя без изменений.
        """
        uid = str(user_id)
        message = (text or "").strip()

        if message.lower() == "/start":
            self.sessions[uid] = Session()  # сбрасываем только этого пользователя
            return "Привет! Я бот-конвертер валют (вариант 3).\n" + self.pairs_prompt()

        session = self.sessions.setdefault(uid, Session())

        if message.lower() == "/help":
            return self.help_text() + "\nТекущее состояние: " + session.state.name

        if session.state is State.CHOOSE_PAIR:
            pair_id = self._parse_pair(message)
            if pair_id is None:
                return "Пара не распознана.\n" + self.pairs_prompt()
            session.pair_id = pair_id
            session.last_amount = None
            session.last_result = None
            session.state = State.ENTER_AMOUNT
            src, dst, rate = PAIRS[pair_id]
            rate_text = format(rate.quantize(Decimal("0.000001")), "f").rstrip("0").rstrip(".")
            return (
                f"Выбрана пара {src} → {dst}.\n"
                f"Учебный курс: 1 {src} = {rate_text} {dst}.\n"
                "Введите положительную сумму (например, 10 или 10,50)."
            )

        if session.state is State.ENTER_AMOUNT:
            amount = self._parse_amount(message)
            if amount is None:
                return (
                    "Неверная сумма. Введите положительное число не больше 1 000 000 000 "
                    "(например, 10.50)."
                )
            assert session.pair_id is not None
            src, dst, rate = PAIRS[session.pair_id]
            try:
                result = (amount * rate).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
            except InvalidOperation:
                return "Неверная сумма: слишком много цифр. Введите более короткое число."
            session.last_amount = amount
            session.last_result = result
            session.state = State.SHOW_RESULT
            return (
                f"Результат: {amount:,.2f} {src} = {result:,.2f} {dst}\n"
                "Напишите «ещё раз» для той же пары или «другая пара» для новой."
            ).replace(",", " ")

        # Третье состояние: решение, что делать дальше после конвертации.
        if session.state is State.SHOW_RESULT:
            normalized = message.casefold().replace("ё", "е")
            if normalized in {"еще", "еще раз", "повторить", "same"}:
                session.state = State.ENTER_AMOUNT
                assert session.pair_id is not None
                src, dst, _ = PAIRS[session.pair_id]
                return f"Повторяем пару {src} → {dst}. Введите следующую сумму."
            if normalized in {"другая пара", "другая", "сменить пару", "change"}:
                session.state = State.CHOOSE_PAIR
                session.pair_id = None
                session.last_amount = None
                session.last_result = None
                return "Выбираем другую пару.\n" + self.pairs_prompt()
            return "Ожидаю «ещё раз» или «другая пара». Состояние не изменилось."

        raise AssertionError("Неизвестное состояние автомата")
