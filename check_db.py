#!/usr/bin/env python3
import sqlite3

conn = sqlite3.connect('db/finance.db')
cursor = conn.cursor()

# Проверяем таблицы
cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
tables = cursor.fetchall()
print("Таблицы:", [row[0] for row in tables])

# Проверяем структуру таблицы category
try:
    cursor.execute("PRAGMA table_info(category)")
    columns = cursor.fetchall()
    print("\nСтруктура таблицы category:")
    for col in columns:
        print(f"  {col[1]} {col[2]}")
except Exception as e:
    print(f"Ошибка при проверке category: {e}")

# Проверяем категории доходов
try:
    cursor.execute("SELECT codename, name, type FROM category WHERE type='income'")
    income_cats = cursor.fetchall()
    print(f"\nКатегории доходов ({len(income_cats)}):")
    for cat in income_cats:
        print(f"  {cat[0]}: {cat[1]} ({cat[2]})")
except Exception as e:
    print(f"Ошибка при проверке доходов: {e}")

conn.close()
