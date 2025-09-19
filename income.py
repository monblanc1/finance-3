"""Работа с доходами — их добавление, удаление, статистики"""
import datetime
import re
from typing import List, NamedTuple, Optional

# import pytz  # Временно отключено для тестирования

import db
import exceptions
from categories import Categories


class Message(NamedTuple):
    """Структура распаршенного сообщения о новом доходе"""
    amount: int
    category_text: str


class Income(NamedTuple):
    """Структура добавленного в БД нового дохода"""
    id: Optional[int]
    amount: int
    category_name: str


def add_income(raw_message: str) -> Income:
    """Добавляет новое сообщение о доходе.
    Принимает на вход текст сообщения, пришедшего в бот."""
    parsed_message = _parse_message(raw_message)
    category = Categories().get_category(
        parsed_message.category_text, category_type='income')
    inserted_row_id = db.insert("income", {
        "amount": parsed_message.amount,
        "created": _get_now_formatted(),
        "category_codename": category.codename,
        "raw_text": raw_message
    })
    return Income(id=None,
                  amount=parsed_message.amount,
                  category_name=category.name)


def get_today_income_statistics() -> str:
    """Возвращает строкой статистику доходов за сегодня"""
    cursor = db.get_cursor()
    cursor.execute("select sum(amount)"
                   "from income where date(created)=date('now', 'localtime')")
    result = cursor.fetchone()
    if not result[0]:
        return "Сегодня ещё нет доходов"
    all_today_income = result[0]
    return f"Доходы сегодня: {all_today_income} руб."


def get_month_income_statistics() -> str:
    """Возвращает строкой статистику доходов за текущий месяц"""
    now = _get_now_datetime()
    first_day_of_month = f'{now.year:04d}-{now.month:02d}-01'
    cursor = db.get_cursor()
    cursor.execute(f"select sum(amount) "
                   f"from income where date(created) >= '{first_day_of_month}'")
    result = cursor.fetchone()
    if not result[0]:
        return "В этом месяце ещё нет доходов"
    all_month_income = result[0]
    return f"Доходы в текущем месяце: {all_month_income} руб."


def get_balance_statistics() -> str:
    """Возвращает баланс (доходы - расходы) за текущий месяц"""
    now = _get_now_datetime()
    first_day_of_month = f'{now.year:04d}-{now.month:02d}-01'
    cursor = db.get_cursor()
    
    # Доходы за месяц
    cursor.execute(f"select sum(amount) "
                   f"from income where date(created) >= '{first_day_of_month}'")
    income_result = cursor.fetchone()
    month_income = income_result[0] if income_result[0] else 0
    
    # Расходы за месяц
    cursor.execute(f"select sum(amount) "
                   f"from expense where date(created) >= '{first_day_of_month}'")
    expense_result = cursor.fetchone()
    month_expenses = expense_result[0] if expense_result[0] else 0
    
    balance = month_income - month_expenses
    balance_text = "положительный" if balance >= 0 else "отрицательный"
    
    return (f"Баланс за текущий месяц:\n"
            f"Доходы: {month_income} руб.\n"
            f"Расходы: {month_expenses} руб.\n"
            f"Баланс: {balance} руб. ({balance_text})")


def last_incomes() -> List[Income]:
    """Возвращает последние несколько доходов"""
    cursor = db.get_cursor()
    cursor.execute(
        "select i.id, i.amount, c.name "
        "from income i left join category c "
        "on c.codename=i.category_codename "
        "order by created desc limit 10")
    rows = cursor.fetchall()
    last_incomes = [Income(id=row[0], amount=row[1], category_name=row[2]) for row in rows]
    return last_incomes


def delete_income(row_id: int) -> None:
    """Удаляет доход по его идентификатору"""
    db.delete("income", row_id)


def get_income_by_period(start_date: str, end_date: str) -> List[dict]:
    """Возвращает доходы за указанный период"""
    cursor = db.get_cursor()
    cursor.execute(
        "select i.amount, i.created, c.name, c.codename "
        "from income i left join category c "
        "on c.codename=i.category_codename "
        f"where date(i.created) >= '{start_date}' and date(i.created) <= '{end_date}' "
        "order by i.created desc")
    rows = cursor.fetchall()
    return [{"amount": row[0], "created": row[1], "category_name": row[2], "category_codename": row[3]} for row in rows]


def get_expenses_by_period(start_date: str, end_date: str) -> List[dict]:
    """Возвращает расходы за указанный период"""
    cursor = db.get_cursor()
    cursor.execute(
        "select e.amount, e.created, c.name, c.codename "
        "from expense e left join category c "
        "on c.codename=e.category_codename "
        f"where date(e.created) >= '{start_date}' and date(e.created) <= '{end_date}' "
        "order by e.created desc")
    rows = cursor.fetchall()
    return [{"amount": row[0], "created": row[1], "category_name": row[2], "category_codename": row[3]} for row in rows]


def _parse_message(raw_message: str) -> Message:
    """Парсит текст пришедшего сообщения о новом доходе."""
    regexp_result = re.match(r"([\d ]+) (.*)", raw_message)
    if not regexp_result or not regexp_result.group(0) \
            or not regexp_result.group(1) or not regexp_result.group(2):
        raise exceptions.NotCorrectMessage(
            "Не могу понять сообщение. Напишите сообщение в формате, "
            "например:\n50000 зарплата")

    amount = regexp_result.group(1).replace(" ", "")
    category_text = regexp_result.group(2).strip().lower()
    return Message(amount=amount, category_text=category_text)


def _get_now_formatted() -> str:
    """Возвращает сегодняшнюю дату строкой"""
    return _get_now_datetime().strftime("%Y-%m-%d %H:%M:%S")


def _get_now_datetime() -> datetime.datetime:
    """Возвращает сегодняшний datetime с учётом времненной зоны Мск."""
    # tz = pytz.timezone("Europe/Moscow")
    # now = datetime.datetime.now(tz)
    now = datetime.datetime.now()  # Временно без timezone
    return now

