#!/usr/bin/env python3
"""
Очистка тестовых данных
"""

import sqlite3
from datetime import datetime

def cleanup_test_data():
    """Очищает все тестовые данные"""
    print("🧹 Очистка тестовых данных...")
    
    conn = sqlite3.connect('db/finance.db')
    cursor = conn.cursor()
    
    # Удаляем все записи расходов и доходов
    cursor.execute("DELETE FROM expense")
    deleted_expenses = cursor.rowcount
    
    cursor.execute("DELETE FROM income")
    deleted_incomes = cursor.rowcount
    
    print(f"✅ Удалено расходов: {deleted_expenses}")
    print(f"✅ Удалено доходов: {deleted_incomes}")
    
    # Проверяем, что база чистая
    cursor.execute("SELECT COUNT(*) FROM expense")
    expense_count = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM income")
    income_count = cursor.fetchone()[0]
    
    print(f"✅ Осталось расходов: {expense_count}")
    print(f"✅ Осталось доходов: {income_count}")
    
    conn.commit()
    conn.close()
    
    print("🎉 База данных очищена и готова к работе!")

if __name__ == "__main__":
    cleanup_test_data()
