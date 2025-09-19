"""Сервер Telegram бота, запускаемый непосредственно"""
import logging
import os

import aiohttp
from aiogram import Bot, Dispatcher, executor, types

import exceptions
import expenses
import income
import charts
from categories import Categories
from middlewares import AccessMiddleware


logging.basicConfig(level=logging.INFO)

API_TOKEN = os.getenv("TELEGRAM_API_TOKEN")
PROXY_URL = os.getenv("TELEGRAM_PROXY_URL")
PROXY_AUTH = aiohttp.BasicAuth(
    login=os.getenv("TELEGRAM_PROXY_LOGIN"),
    password=os.getenv("TELEGRAM_PROXY_PASSWORD")
)
ACCESS_ID = os.getenv("TELEGRAM_ACCESS_ID")

bot = Bot(token=API_TOKEN, proxy=PROXY_URL, proxy_auth=PROXY_AUTH)
dp = Dispatcher(bot)
dp.middleware.setup(AccessMiddleware(ACCESS_ID))


@dp.message_handler(commands=['start', 'help'])
async def send_welcome(message: types.Message):
    """Отправляет приветственное сообщение и помощь по боту"""
    await message.answer(
        "💰 Бот для учёта финансов\n\n"
        "📝 Добавить расход: 250 такси\n"
        "💰 Добавить доход: 50000 зарплата\n\n"
        "📊 Статистика:\n"
        "• Сегодняшняя статистика: /today\n"
        "• За текущий месяц: /month\n"
        "• Баланс: /balance\n\n"
        "📋 Просмотр записей:\n"
        "• Последние расходы: /expenses\n"
        "• Последние доходы: /incomes\n"
        "• Категории: /categories\n\n"
        "📈 Аналитика и графики:\n"
        "• Графики расходов: /charts_expenses\n"
        "• Графики доходов: /charts_income\n"
        "• График баланса: /charts_balance\n"
        "• Сравнение месяцев: /charts_comparison\n"
        "• Тренды: /charts_trends")


@dp.message_handler(lambda message: message.text.startswith('/del'))
async def del_expense(message: types.Message):
    """Удаляет одну запись о расходе по её идентификатору"""
    row_id = int(message.text[4:])
    expenses.delete_expense(row_id)
    answer_message = "Удалил расход"
    await message.answer(answer_message)


@dp.message_handler(lambda message: message.text.startswith('/del_income'))
async def del_income(message: types.Message):
    """Удаляет одну запись о доходе по её идентификатору"""
    row_id = int(message.text[11:])
    income.delete_income(row_id)
    answer_message = "Удалил доход"
    await message.answer(answer_message)


@dp.message_handler(commands=['categories'])
async def categories_list(message: types.Message):
    """Отправляет список всех категорий"""
    categories = Categories()
    expense_categories = categories.get_categories_by_type('expense')
    income_categories = categories.get_categories_by_type('income')
    
    expense_text = "💸 Категории расходов:\n\n* " +\
            ("\n* ".join([c.name+' ('+", ".join(c.aliases)+')' for c in expense_categories]))
    
    income_text = "\n\n💰 Категории доходов:\n\n* " +\
            ("\n* ".join([c.name+' ('+", ".join(c.aliases)+')' for c in income_categories]))
    
    answer_message = expense_text + income_text
    await message.answer(answer_message)


@dp.message_handler(commands=['today'])
async def today_statistics(message: types.Message):
    """Отправляет сегодняшнюю статистику трат и доходов"""
    expense_stats = expenses.get_today_statistics()
    income_stats = income.get_today_income_statistics()
    answer_message = f"{expense_stats}\n\n{income_stats}"
    await message.answer(answer_message)


@dp.message_handler(commands=['month'])
async def month_statistics(message: types.Message):
    """Отправляет статистику трат и доходов текущего месяца"""
    expense_stats = expenses.get_month_statistics()
    income_stats = income.get_month_income_statistics()
    answer_message = f"{expense_stats}\n\n{income_stats}"
    await message.answer(answer_message)


@dp.message_handler(commands=['balance'])
async def balance_statistics(message: types.Message):
    """Отправляет баланс за текущий месяц"""
    answer_message = income.get_balance_statistics()
    await message.answer(answer_message)


@dp.message_handler(commands=['expenses'])
async def list_expenses(message: types.Message):
    """Отправляет последние несколько записей о расходах"""
    last_expenses = expenses.last()
    if not last_expenses:
        await message.answer("Расходы ещё не заведены")
        return

    last_expenses_rows = [
        f"{expense.amount} руб. на {expense.category_name} — нажми "
        f"/del{expense.id} для удаления"
        for expense in last_expenses]
    answer_message = "💸 Последние расходы:\n\n* " + "\n\n* "\
            .join(last_expenses_rows)
    await message.answer(answer_message)


@dp.message_handler(commands=['incomes'])
async def list_incomes(message: types.Message):
    """Отправляет последние несколько записей о доходах"""
    last_incomes = income.last_incomes()
    if not last_incomes:
        await message.answer("Доходы ещё не заведены")
        return

    last_incomes_rows = [
        f"{inc.amount} руб. от {inc.category_name} — нажми "
        f"/del_income{inc.id} для удаления"
        for inc in last_incomes]
    answer_message = "💰 Последние доходы:\n\n* " + "\n\n* "\
            .join(last_incomes_rows)
    await message.answer(answer_message)


# Команды для графиков
@dp.message_handler(commands=['charts_expenses'])
async def send_expenses_chart(message: types.Message):
    """Отправляет круговую диаграмму расходов"""
    try:
        chart_path = charts.create_expenses_pie_chart(30)
        if chart_path:
            with open(chart_path, 'rb') as photo:
                await message.answer_photo(photo, caption="📊 Расходы по категориям за 30 дней")
        else:
            await message.answer("Нет данных для построения графика расходов")
    except Exception as e:
        await message.answer(f"Ошибка при создании графика: {str(e)}")


@dp.message_handler(commands=['charts_income'])
async def send_income_chart(message: types.Message):
    """Отправляет круговую диаграмму доходов"""
    try:
        chart_path = charts.create_income_pie_chart(30)
        if chart_path:
            with open(chart_path, 'rb') as photo:
                await message.answer_photo(photo, caption="📊 Доходы по категориям за 30 дней")
        else:
            await message.answer("Нет данных для построения графика доходов")
    except Exception as e:
        await message.answer(f"Ошибка при создании графика: {str(e)}")


@dp.message_handler(commands=['charts_balance'])
async def send_balance_chart(message: types.Message):
    """Отправляет график баланса"""
    try:
        chart_path = charts.create_balance_chart(30)
        if chart_path:
            with open(chart_path, 'rb') as photo:
                await message.answer_photo(photo, caption="📊 Дневной баланс за 30 дней")
        else:
            await message.answer("Нет данных для построения графика баланса")
    except Exception as e:
        await message.answer(f"Ошибка при создании графика: {str(e)}")


@dp.message_handler(commands=['charts_comparison'])
async def send_comparison_chart(message: types.Message):
    """Отправляет график сравнения месяцев"""
    try:
        chart_path = charts.create_monthly_comparison_chart()
        if chart_path:
            with open(chart_path, 'rb') as photo:
                await message.answer_photo(photo, caption="📊 Сравнение доходов и расходов по месяцам")
        else:
            await message.answer("Нет данных для построения графика сравнения")
    except Exception as e:
        await message.answer(f"Ошибка при создании графика: {str(e)}")


@dp.message_handler(commands=['charts_trends'])
async def send_trends_chart(message: types.Message):
    """Отправляет график трендов"""
    try:
        chart_path = charts.create_trend_chart(30)
        if chart_path:
            with open(chart_path, 'rb') as photo:
                await message.answer_photo(photo, caption="📊 Тренды доходов и расходов за 30 дней")
        else:
            await message.answer("Нет данных для построения графика трендов")
    except Exception as e:
        await message.answer(f"Ошибка при создании графика: {str(e)}")


@dp.message_handler()
async def add_transaction(message: types.Message):
    """Добавляет новый расход или доход"""
    text = message.text.lower().strip()
    
    # Проверяем, является ли это доходом (начинается с + или содержит ключевые слова доходов)
    income_keywords = ['зарплата', 'фриланс', 'инвестиции', 'бизнес', 'подарок', 'премия', 'дивиденды']
    is_income = text.startswith('+') or any(keyword in text for keyword in income_keywords)
    
    if is_income:
        # Убираем + если есть
        if text.startswith('+'):
            text = text[1:].strip()
        
        try:
            income_record = income.add_income(text)
            answer_message = (
                f"💰 Добавлен доход {income_record.amount} руб от {income_record.category_name}.\n\n"
                f"{income.get_today_income_statistics()}")
            await message.answer(answer_message)
        except exceptions.NotCorrectMessage as e:
            await message.answer(str(e))
    else:
        # Обрабатываем как расход
        try:
            expense = expenses.add_expense(message.text)
            answer_message = (
                f"💸 Добавлен расход {expense.amount} руб на {expense.category_name}.\n\n"
                f"{expenses.get_today_statistics()}")
            await message.answer(answer_message)
        except exceptions.NotCorrectMessage as e:
            await message.answer(str(e))


if __name__ == '__main__':
    executor.start_polling(dp, skip_updates=True)
