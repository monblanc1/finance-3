#!/usr/bin/env python3
"""
Простой тест основных функций бота
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def test_imports():
    """Тестирует импорт модулей"""
    print("🔍 Тестирование импортов...")
    
    try:
        import db
        print("✅ db - OK")
    except Exception as e:
        print(f"❌ db - {e}")
        return False
    
    try:
        import categories
        print("✅ categories - OK")
    except Exception as e:
        print(f"❌ categories - {e}")
        return False
    
    try:
        import expenses
        print("✅ expenses - OK")
    except Exception as e:
        print(f"❌ expenses - {e}")
        return False
    
    try:
        import income
        print("✅ income - OK")
    except Exception as e:
        print(f"❌ income - {e}")
        return False
    
    return True


def test_categories():
    """Тестирует работу с категориями"""
    print("\n📂 Тестирование категорий...")
    
    try:
        from categories import Categories
        categories = Categories()
        
        # Тестируем поиск категории расхода
        expense_cat = categories.get_category("такси", "expense")
        if expense_cat:
            print(f"✅ Найдена категория расхода: {expense_cat.codename}")
        else:
            print("❌ Не найдена категория расхода 'такси'")
        
        # Тестируем поиск категории дохода
        income_cat = categories.get_category("зарплата", "income")
        if income_cat:
            print(f"✅ Найдена категория дохода: {income_cat.codename}")
        else:
            print("❌ Не найдена категория дохода 'зарплата'")
        
        return True
        
    except Exception as e:
        print(f"❌ Ошибка в тестах категорий: {e}")
        return False


def test_expenses():
    """Тестирует функции расходов"""
    print("\n💸 Тестирование расходов...")
    
    try:
        import expenses
        
        # Добавляем тестовый расход
        expense = expenses.add_expense("500 продукты")
        print(f"✅ Добавлен расход: {expense.amount} руб")
        
        # Получаем статистику
        today_stats = expenses.get_today_statistics()
        print(f"✅ Статистика получена: {len(today_stats)} символов")
        
        return True
        
    except Exception as e:
        print(f"❌ Ошибка в тестах расходов: {e}")
        return False


def test_income():
    """Тестирует функции доходов"""
    print("\n💰 Тестирование доходов...")
    
    try:
        import income
        
        # Добавляем тестовый доход
        income_record = income.add_income("30000 зарплата")
        print(f"✅ Добавлен доход: {income_record.amount} руб")
        
        # Получаем статистику
        today_income = income.get_today_income_statistics()
        print(f"✅ Статистика доходов получена: {len(today_income)} символов")
        
        return True
        
    except Exception as e:
        print(f"❌ Ошибка в тестах доходов: {e}")
        return False


def main():
    """Основная функция тестирования"""
    print("🤖 Простое тестирование Telegram Finance Bot")
    print("=" * 50)
    
    # Проверяем наличие базы данных
    if not os.path.exists('db/finance.db'):
        print("❌ База данных не найдена!")
        return
    
    # Запускаем тесты
    success = True
    
    if not test_imports():
        success = False
    
    if not test_categories():
        success = False
    
    if not test_expenses():
        success = False
    
    if not test_income():
        success = False
    
    if success:
        print("\n✅ Все тесты прошли успешно!")
        print("🎉 Бот готов к работе!")
    else:
        print("\n❌ Некоторые тесты не прошли")
        print("🔧 Требуется исправление ошибок")


if __name__ == "__main__":
    main()
