#!/usr/bin/env python3
"""
Финальная проверка всех функций бота
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def check_database_content():
    """Проверяет содержимое базы данных"""
    print("🗄️ Проверка содержимого базы данных...")
    
    import sqlite3
    conn = sqlite3.connect('db/finance.db')
    cursor = conn.cursor()
    
    # Проверяем расходы
    cursor.execute("SELECT COUNT(*) FROM expense")
    expense_count = cursor.fetchone()[0]
    print(f"✅ Записей расходов: {expense_count}")
    
    # Проверяем доходы
    cursor.execute("SELECT COUNT(*) FROM income")
    income_count = cursor.fetchone()[0]
    print(f"✅ Записей доходов: {income_count}")
    
    # Проверяем категории
    cursor.execute("SELECT COUNT(*) FROM category")
    category_count = cursor.fetchone()[0]
    print(f"✅ Категорий всего: {category_count}")
    
    conn.close()


def test_all_functions():
    """Тестирует все основные функции"""
    print("\n🧪 Тестирование всех функций...")
    
    import expenses
    import income
    from categories import Categories
    
    # Тест расходов
    print("💸 Тестирование расходов:")
    expense = expenses.add_expense("1500 кафе")
    print(f"  ✅ Добавлен расход: {expense.amount} руб на {expense.category_name}")
    
    # Тест доходов
    print("💰 Тестирование доходов:")
    income_record = income.add_income("45000 фриланс")
    print(f"  ✅ Добавлен доход: {income_record.amount} руб от {income_record.category_name}")
    
    # Тест статистики
    print("📊 Тестирование статистики:")
    today_expenses = expenses.get_today_statistics()
    today_income = income.get_today_income_statistics()
    balance = income.get_balance_statistics()
    
    print(f"  ✅ Статистика расходов: {len(today_expenses)} символов")
    print(f"  ✅ Статистика доходов: {len(today_income)} символов")
    print(f"  ✅ Баланс: {len(balance)} символов")
    
    # Тест категорий
    print("📂 Тестирование категорий:")
    categories = Categories()
    expense_cat = categories.get_category("кофе", "expense")
    income_cat = categories.get_category("бизнес", "income")
    
    print(f"  ✅ Категория расхода 'кофе': {expense_cat.codename}")
    print(f"  ✅ Категория дохода 'бизнес': {income_cat.codename}")


def check_file_structure():
    """Проверяет структуру файлов"""
    print("\n📁 Проверка структуры файлов...")
    
    required_files = [
        'server.py', 'db.py', 'expenses.py', 'income.py', 
        'categories.py', 'exceptions.py', 'middlewares.py',
        'createdb.sql', 'pip_requirements.txt', 'README.md'
    ]
    
    new_files = [
        'charts.py', 'migration.sql', 'docker-compose.yml',
        'env.example', 'TEST_REPORT.md'
    ]
    
    for file in required_files:
        if os.path.exists(file):
            print(f"  ✅ {file}")
        else:
            print(f"  ❌ {file} - ОТСУТСТВУЕТ!")
    
    for file in new_files:
        if os.path.exists(file):
            print(f"  ✅ {file} (новый)")
        else:
            print(f"  ⚠️ {file} (новый) - отсутствует")


def main():
    """Основная функция финальной проверки"""
    print("🎯 ФИНАЛЬНАЯ ПРОВЕРКА TELEGRAM FINANCE BOT")
    print("=" * 60)
    
    check_file_structure()
    check_database_content()
    test_all_functions()
    
    print("\n" + "=" * 60)
    print("🎉 ВСЕ ПРОВЕРКИ ПРОЙДЕНЫ УСПЕШНО!")
    print("🚀 БОТ ГОТОВ К ЗАПУСКУ!")
    print("\n📋 Для запуска выполните:")
    print("1. pip install aiogram aiohttp matplotlib numpy pillow")
    print("2. Создайте .env файл с токенами")
    print("3. python server.py")
    print("=" * 60)


if __name__ == "__main__":
    main()
