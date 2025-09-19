#!/usr/bin/env python3
"""
Базовый тестовый скрипт для проверки работы бота без графиков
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


def test_categories():
    """Тестирует работу с категориями"""
    print("\n📂 Тестирование категорий...")
    
    try:
        categories = Categories()
        
        # Тестируем поиск категории расхода
        expense_cat = categories.get_category("такси", "expense")
        print(f"✅ Категория расхода 'такси': {expense_cat.name}")
        
        # Тестируем поиск категории дохода
        income_cat = categories.get_category("зарплата", "income")
        print(f"✅ Категория дохода 'зарплата': {income_cat.name}")
        
        # Тестируем получение всех категорий по типу
        expense_cats = categories.get_categories_by_type('expense')
        income_cats = categories.get_categories_by_type('income')
        print(f"✅ Всего категорий расходов: {len(expense_cats)}")
        print(f"✅ Всего категорий доходов: {len(income_cats)}")
        
    except Exception as e:
        print(f"❌ Ошибка в тестах категорий: {e}")


def cleanup_test_data():
    """Очищает тестовые данные"""
    print("\n🧹 Очистка тестовых данных...")
    
    try:
        cursor = db.get_cursor()
        
        # Удаляем тестовые записи (созданные сегодня)
        today = datetime.now().strftime('%Y-%m-%d')
        cursor.execute(f"DELETE FROM expense WHERE date(created) = '{today}'")
        deleted_expenses = cursor.rowcount
        
        cursor.execute(f"DELETE FROM income WHERE date(created) = '{today}'")
        deleted_incomes = cursor.rowcount
        
        print(f"✅ Удалено расходов: {deleted_expenses}")
        print(f"✅ Удалено доходов: {deleted_incomes}")
        
    except Exception as e:
        print(f"❌ Ошибка при очистке: {e}")


def main():
    """Основная функция тестирования"""
    print("🤖 Тестирование Telegram Finance Bot (базовая версия)")
    print("=" * 60)
    
    # Проверяем наличие базы данных
    if not os.path.exists('db/finance.db'):
        print("❌ База данных не найдена. Запустите бота хотя бы один раз.")
        return
    
    # Запускаем тесты
    test_database()
    test_categories()
    test_expenses()
    test_income()
    
    # Спрашиваем об очистке
    cleanup = input("\n🧹 Очистить тестовые данные? (y/n): ").lower().strip()
    if cleanup in ['y', 'yes', 'да', 'д']:
        cleanup_test_data()
    
    print("\n✅ Базовое тестирование завершено!")
    print("\n📝 Примечание: Для полного тестирования с графиками установите matplotlib, numpy и pillow")


if __name__ == "__main__":
    main()
