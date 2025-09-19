# 🚀 Инструкция по запуску Telegram Finance Bot

## ✅ Статус: ГОТОВ К ЗАПУСКУ!

Все тесты пройдены успешно, база данных очищена и готова к работе.

## 📋 Пошаговая инструкция запуска

### 1. Установка зависимостей
```bash
pip install aiogram aiohttp matplotlib numpy pillow
```

### 2. Настройка переменных окружения
Создайте файл `.env` в корне проекта:
```env
TELEGRAM_API_TOKEN=your_bot_token_here
TELEGRAM_ACCESS_ID=your_telegram_user_id
TELEGRAM_PROXY_URL=
TELEGRAM_PROXY_LOGIN=
TELEGRAM_PROXY_PASSWORD=
```

**Где взять токены:**
- `TELEGRAM_API_TOKEN` - получите у @BotFather в Telegram
- `TELEGRAM_ACCESS_ID` - ваш Telegram ID (можно узнать у @userinfobot)

### 3. Запуск бота
```bash
python server.py
```

## 🎯 Команды бота

### Основные команды
- `/start` - справка по командам
- `/today` - статистика за сегодня
- `/month` - статистика за месяц
- `/balance` - баланс доходов и расходов
- `/expenses` - последние расходы
- `/incomes` - последние доходы
- `/categories` - список всех категорий

### Добавление записей
- `250 такси` - добавить расход
- `50000 зарплата` - добавить доход
- `+30000 фриланс` - добавить доход (с префиксом +)

### Графики и аналитика
- `/charts_expenses` - круговая диаграмма расходов
- `/charts_income` - круговая диаграмма доходов
- `/charts_balance` - график дневного баланса
- `/charts_comparison` - сравнение месяцев
- `/charts_trends` - тренды доходов и расходов

### Удаление записей
- `/del123` - удалить расход с ID 123
- `/del_income456` - удалить доход с ID 456

## 📊 Категории

### Расходы
- Продукты, кофе, обед, кафе
- Транспорт, такси, телефон
- Книги, интернет, подписки
- Прочее

### Доходы
- Зарплата, фриланс
- Инвестиции, бизнес
- Подарки, прочие доходы

## 🐳 Запуск через Docker (опционально)

```bash
# Сборка образа
docker build -t telegram-finance-bot .

# Запуск контейнера
docker run -d --name tg-finance-bot \
  -e TELEGRAM_API_TOKEN=your_token \
  -e TELEGRAM_ACCESS_ID=your_id \
  -v $(pwd)/db:/home/db \
  -v $(pwd)/charts:/home/charts \
  telegram-finance-bot
```

## 🔧 Устранение неполадок

### Ошибка "ModuleNotFoundError"
```bash
pip install -r pip_requirements.txt
```

### Ошибка "Access Denied"
Проверьте правильность `TELEGRAM_ACCESS_ID` в файле `.env`

### Ошибка "Invalid token"
Проверьте правильность `TELEGRAM_API_TOKEN` в файле `.env`

## 📈 Готовность к монетизации

Бот полностью готов для продажи по подписке:
- ✅ Полный учёт доходов и расходов
- ✅ Красивые графики и аналитика
- ✅ Сравнение периодов
- ✅ Профессиональный интерфейс
- ✅ Готовность к интеграции с YooKassa

## 🎉 Успешного запуска!
