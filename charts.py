"""Генерация графиков и диаграмм для аналитики"""
import datetime
import os
from typing import List, Dict, Tuple

import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import numpy as np
from matplotlib import font_manager

import income
import expenses


# Настройка шрифтов для корректного отображения русского текста
plt.rcParams['font.family'] = ['DejaVu Sans', 'Liberation Sans', 'Arial']
plt.rcParams['axes.unicode_minus'] = False


def create_expenses_pie_chart(period_days: int = 30) -> str:
    """Создаёт круговую диаграмму расходов за указанный период"""
    end_date = datetime.date.today()
    start_date = end_date - datetime.timedelta(days=period_days)
    
    expenses_data = expenses.get_expenses_by_period(
        start_date.strftime('%Y-%m-%d'), 
        end_date.strftime('%Y-%m-%d')
    )
    
    if not expenses_data:
        return None
    
    # Группируем по категориям
    category_totals = {}
    for expense in expenses_data:
        category = expense['category_name']
        amount = expense['amount']
        category_totals[category] = category_totals.get(category, 0) + amount
    
    # Создаём диаграмму
    fig, ax = plt.subplots(figsize=(10, 8))
    labels = list(category_totals.keys())
    sizes = list(category_totals.values())
    colors = plt.cm.Set3(np.linspace(0, 1, len(labels)))
    
    wedges, texts, autotexts = ax.pie(sizes, labels=labels, autopct='%1.1f%%', 
                                     colors=colors, startangle=90)
    
    # Улучшаем читаемость
    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_fontweight('bold')
    
    ax.set_title(f'Расходы по категориям за {period_days} дней', fontsize=16, fontweight='bold')
    
    # Сохраняем график
    filename = f'expenses_pie_{period_days}d.png'
    filepath = os.path.join('charts', filename)
    os.makedirs('charts', exist_ok=True)
    plt.savefig(filepath, dpi=300, bbox_inches='tight', facecolor='white')
    plt.close()
    
    return filepath


def create_income_pie_chart(period_days: int = 30) -> str:
    """Создаёт круговую диаграмму доходов за указанный период"""
    end_date = datetime.date.today()
    start_date = end_date - datetime.timedelta(days=period_days)
    
    income_data = income.get_income_by_period(
        start_date.strftime('%Y-%m-%d'), 
        end_date.strftime('%Y-%m-%d')
    )
    
    if not income_data:
        return None
    
    # Группируем по категориям
    category_totals = {}
    for inc in income_data:
        category = inc['category_name']
        amount = inc['amount']
        category_totals[category] = category_totals.get(category, 0) + amount
    
    # Создаём диаграмму
    fig, ax = plt.subplots(figsize=(10, 8))
    labels = list(category_totals.keys())
    sizes = list(category_totals.values())
    colors = plt.cm.Greens(np.linspace(0.3, 0.8, len(labels)))
    
    wedges, texts, autotexts = ax.pie(sizes, labels=labels, autopct='%1.1f%%', 
                                     colors=colors, startangle=90)
    
    # Улучшаем читаемость
    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_fontweight('bold')
    
    ax.set_title(f'Доходы по категориям за {period_days} дней', fontsize=16, fontweight='bold')
    
    # Сохраняем график
    filename = f'income_pie_{period_days}d.png'
    filepath = os.path.join('charts', filename)
    os.makedirs('charts', exist_ok=True)
    plt.savefig(filepath, dpi=300, bbox_inches='tight', facecolor='white')
    plt.close()
    
    return filepath


def create_balance_chart(period_days: int = 30) -> str:
    """Создаёт график баланса (доходы - расходы) по дням"""
    end_date = datetime.date.today()
    start_date = end_date - datetime.timedelta(days=period_days)
    
    # Получаем данные по дням
    daily_balance = {}
    current_date = start_date
    
    while current_date <= end_date:
        date_str = current_date.strftime('%Y-%m-%d')
        
        # Доходы за день
        daily_income = income.get_income_by_period(date_str, date_str)
        income_sum = sum(item['amount'] for item in daily_income)
        
        # Расходы за день
        daily_expenses = expenses.get_expenses_by_period(date_str, date_str)
        expense_sum = sum(item['amount'] for item in daily_expenses)
        
        daily_balance[current_date] = income_sum - expense_sum
        current_date += datetime.timedelta(days=1)
    
    # Создаём график
    fig, ax = plt.subplots(figsize=(12, 6))
    dates = list(daily_balance.keys())
    balances = list(daily_balance.values())
    
    # Разделяем положительные и отрицательные значения
    positive_balances = [b if b >= 0 else 0 for b in balances]
    negative_balances = [b if b < 0 else 0 for b in balances]
    
    ax.bar(dates, positive_balances, color='green', alpha=0.7, label='Положительный баланс')
    ax.bar(dates, negative_balances, color='red', alpha=0.7, label='Отрицательный баланс')
    
    # Настройка осей
    ax.set_xlabel('Дата')
    ax.set_ylabel('Баланс (руб.)')
    ax.set_title(f'Дневной баланс за {period_days} дней', fontsize=16, fontweight='bold')
    ax.legend()
    ax.grid(True, alpha=0.3)
    
    # Форматирование дат на оси X
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%d.%m'))
    ax.xaxis.set_major_locator(mdates.DayLocator(interval=max(1, period_days // 10)))
    plt.xticks(rotation=45)
    
    # Добавляем линию нуля
    ax.axhline(y=0, color='black', linestyle='-', alpha=0.3)
    
    # Сохраняем график
    filename = f'balance_chart_{period_days}d.png'
    filepath = os.path.join('charts', filename)
    os.makedirs('charts', exist_ok=True)
    plt.savefig(filepath, dpi=300, bbox_inches='tight', facecolor='white')
    plt.close()
    
    return filepath


def create_monthly_comparison_chart() -> str:
    """Создаёт график сравнения доходов и расходов по месяцам"""
    # Получаем данные за последние 6 месяцев
    end_date = datetime.date.today()
    months_data = []
    
    for i in range(6):
        month_date = end_date - datetime.timedelta(days=30 * i)
        month_start = month_date.replace(day=1)
        if i == 0:
            month_end = end_date
        else:
            next_month = month_date.replace(day=28) + datetime.timedelta(days=4)
            month_end = next_month - datetime.timedelta(days=next_month.day)
        
        # Доходы за месяц
        month_income = income.get_income_by_period(
            month_start.strftime('%Y-%m-%d'), 
            month_end.strftime('%Y-%m-%d')
        )
        income_sum = sum(item['amount'] for item in month_income)
        
        # Расходы за месяц
        month_expenses = expenses.get_expenses_by_period(
            month_start.strftime('%Y-%m-%d'), 
            month_end.strftime('%Y-%m-%d')
        )
        expense_sum = sum(item['amount'] for item in month_expenses)
        
        months_data.append({
            'month': month_start.strftime('%Y-%m'),
            'income': income_sum,
            'expenses': expense_sum,
            'balance': income_sum - expense_sum
        })
    
    months_data.reverse()  # От старых к новым
    
    # Создаём график
    fig, ax = plt.subplots(figsize=(12, 8))
    months = [data['month'] for data in months_data]
    incomes = [data['income'] for data in months_data]
    expenses = [data['expenses'] for data in months_data]
    
    x = np.arange(len(months))
    width = 0.35
    
    bars1 = ax.bar(x - width/2, incomes, width, label='Доходы', color='green', alpha=0.7)
    bars2 = ax.bar(x + width/2, expenses, width, label='Расходы', color='red', alpha=0.7)
    
    # Добавляем значения на столбцы
    for bar in bars1:
        height = bar.get_height()
        if height > 0:
            ax.text(bar.get_x() + bar.get_width()/2., height + height*0.01,
                   f'{int(height)}', ha='center', va='bottom', fontsize=8)
    
    for bar in bars2:
        height = bar.get_height()
        if height > 0:
            ax.text(bar.get_x() + bar.get_width()/2., height + height*0.01,
                   f'{int(height)}', ha='center', va='bottom', fontsize=8)
    
    ax.set_xlabel('Месяц')
    ax.set_ylabel('Сумма (руб.)')
    ax.set_title('Сравнение доходов и расходов по месяцам', fontsize=16, fontweight='bold')
    ax.set_xticks(x)
    ax.set_xticklabels(months)
    ax.legend()
    ax.grid(True, alpha=0.3)
    
    # Сохраняем график
    filename = 'monthly_comparison.png'
    filepath = os.path.join('charts', filename)
    os.makedirs('charts', exist_ok=True)
    plt.savefig(filepath, dpi=300, bbox_inches='tight', facecolor='white')
    plt.close()
    
    return filepath


def create_trend_chart(period_days: int = 30) -> str:
    """Создаёт график трендов доходов и расходов"""
    end_date = datetime.date.today()
    start_date = end_date - datetime.timedelta(days=period_days)
    
    # Получаем данные по дням
    daily_data = []
    current_date = start_date
    
    while current_date <= end_date:
        date_str = current_date.strftime('%Y-%m-%d')
        
        # Доходы за день
        daily_income = income.get_income_by_period(date_str, date_str)
        income_sum = sum(item['amount'] for item in daily_income)
        
        # Расходы за день
        daily_expenses = expenses.get_expenses_by_period(date_str, date_str)
        expense_sum = sum(item['amount'] for item in daily_expenses)
        
        daily_data.append({
            'date': current_date,
            'income': income_sum,
            'expenses': expense_sum
        })
        current_date += datetime.timedelta(days=1)
    
    # Создаём график
    fig, ax = plt.subplots(figsize=(12, 6))
    dates = [data['date'] for data in daily_data]
    incomes = [data['income'] for data in daily_data]
    expenses = [data['expenses'] for data in daily_data]
    
    ax.plot(dates, incomes, label='Доходы', color='green', linewidth=2, marker='o', markersize=4)
    ax.plot(dates, expenses, label='Расходы', color='red', linewidth=2, marker='s', markersize=4)
    
    ax.set_xlabel('Дата')
    ax.set_ylabel('Сумма (руб.)')
    ax.set_title(f'Тренды доходов и расходов за {period_days} дней', fontsize=16, fontweight='bold')
    ax.legend()
    ax.grid(True, alpha=0.3)
    
    # Форматирование дат на оси X
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%d.%m'))
    ax.xaxis.set_major_locator(mdates.DayLocator(interval=max(1, period_days // 10)))
    plt.xticks(rotation=45)
    
    # Сохраняем график
    filename = f'trend_chart_{period_days}d.png'
    filepath = os.path.join('charts', filename)
    os.makedirs('charts', exist_ok=True)
    plt.savefig(filepath, dpi=300, bbox_inches='tight', facecolor='white')
    plt.close()
    
    return filepath
