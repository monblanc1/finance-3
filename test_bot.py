#!/usr/bin/env python3
"""
Тестовый скрипт для проверки работы бота
Запустите этот скрипт для тестирования основных функций
"""

import os
import sys
import sqlite3
from datetime import datetime, timedelta

# Добавляем текущую директорию в путь для импорта модулей
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import db
import expenses
import income
import charts
from categories import Categories


def test_database():
    """Тестирует работу с базой данных"""
    print("🔍 Тестирование базы данных...")
    
    # Проверяем подключение
    cursor = db.get_cursor()
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
    tables = cursor.fetchall()
    print(f"✅ Найдено таблиц: {len(tables)}")
    
    # Проверяем категории
    categories = Categories()
    expense_cats = categories.get_categories_by_type('expense')
    income_cats = categories.get_categories_by_type('income')
    print(f"✅ Категории расходов: {len(expense_cats)}")
    print(f"✅ Категории доходов: {len(income_cats)}")


def test_expenses():
    """Тестирует функции расходов"""
    print("\n💸 Тестирование расходов...")
    
    try:
        # Добавляем тестовый расход
        expense = expenses.add_expense("1000 продукты")
        print(f"✅ Добавлен расход: {expense.amount} руб на {expense.category_name}")
        
        # Получаем статистику
        today_stats = expenses.get_today_statistics()
        print(f"✅ Статистика за сегодня: {today_stats[:50]}...")
        
        # Получаем последние расходы
        last_expenses = expenses.last()
        print(f"✅ Последних расходов: {len(last_expenses)}")
        
    except Exception as e:
        print(f"❌ Ошибка в тестах расходов: {e}")


def test_income():
    """Тестирует функции доходов"""
    print("\n💰 Тестирование доходов...")
    
    try:
        # Добавляем тестовый доход
        income_record = income.add_income("50000 зарплата")
        print(f"✅ Добавлен доход: {income_record.amount} руб от {income_record.category_name}")
        
        # Получаем статистику
        today_income = income.get_today_income_statistics()
        print(f"✅ Доходы за сегодня: {today_income}")
        
        # Получаем баланс
        balance = income.get_balance_statistics()
        print(f"✅ Баланс: {balance[:50]}...")
        
        # Получаем последние доходы
        last_incomes = income.last_incomes()
        print(f"✅ Последних доходов: {len(last_incomes)}")
        
    except Exception as e:
        print(f"❌ Ошибка в тестах доходов: {e}")


def test_charts():
    """Тестирует генерацию графиков"""
    print("\n📊 Тестирование графиков...")
    
    try:
        # Создаём папку для графиков если её нет
        os.makedirs('charts', exist_ok=True)
        
        # Тестируем создание графиков
        charts_to_test = [
            ("Круговая диаграмма расходов", lambda: charts.create_expenses_pie_chart(30)),
            ("Круговая диаграмма доходов", lambda: charts.create_income_pie_chart(30)),
            ("График баланса", lambda: charts.create_balance_chart(30)),
            ("Сравнение месяцев", lambda: charts.create_monthly_comparison_chart()),
            ("График трендов", lambda: charts.create_trend_chart(30))
        ]
        
        for chart_name, chart_func in charts_to_test:
            try:
                chart_path = chart_func()
                if chart_path and os.path.exists(chart_path):
                    print(f"✅ {chart_name}: {chart_path}")
                else:
                    print(f"⚠️ {chart_name}: нет данных для графика")
            except Exception as e:
                print(f"❌ {chart_name}: {e}")
                
    except Exception as e:
        print(f"❌ Ошибка в тестах графиков: {e}")


def cleanup_test_data():
    """Очищает тестовые данные"""
    print("\n🧹 Очистка тестовых данных...")
    
    try:
        cursor = db.get_cursor()
        
        # Удаляем тестовые записи (созданные сегодня)
        today = datetime.now().strftime('%Y-%m-%d')
        cursor.execute(f"DELETE FROM expense WHERE date(created) = '{today}'")
        cursor.execute(f"DELETE FROM income WHERE date(created) = '{today}'")
        
        deleted_expenses = cursor.rowcount
        cursor.execute(f"DELETE FROM income WHERE date(created) = '{today}'")
        deleted_incomes = cursor.rowcount
        
        print(f"✅ Удалено расходов: {deleted_expenses}")
        print(f"✅ Удалено доходов: {deleted_incomes}")
        
    except Exception as e:
        print(f"❌ Ошибка при очистке: {e}")


def main():
    """Основная функция тестирования"""
    print("🤖 Тестирование Telegram Finance Bot")
    print("=" * 50)
    
    # Проверяем наличие базы данных
    if not os.path.exists('db/finance.db'):
        print("❌ База данных не найдена. Запустите бота хотя бы один раз.")
        return
    
    # Запускаем тесты
    test_database()
    test_expenses()
    test_income()
    test_charts()
    
    # Спрашиваем об очистке
    cleanup = input("\n🧹 Очистить тестовые данные? (y/n): ").lower().strip()
    if cleanup in ['y', 'yes', 'да', 'д']:
        cleanup_test_data()
    
    print("\n✅ Тестирование завершено!")


if __name__ == "__main__":
    main()
