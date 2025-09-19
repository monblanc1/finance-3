-- Миграция для добавления поддержки доходов
-- Выполните эти команды в SQLite для обновления существующей базы данных

-- Добавляем колонку type в таблицу category
ALTER TABLE category ADD COLUMN type varchar(10) DEFAULT 'expense';

-- Обновляем существующие категории как расходы
UPDATE category SET type = 'expense' WHERE type IS NULL;

-- Добавляем категории доходов
INSERT INTO category (codename, name, is_base_expense, aliases, type)
VALUES
    ("salary", "зарплата", true, "зарплата, оклад, зп", "income"),
    ("freelance", "фриланс", false, "фриланс, подработка, заказ", "income"),
    ("investments", "инвестиции", false, "дивиденды, проценты, инвестиции", "income"),
    ("business", "бизнес", false, "бизнес, продажи, доход", "income"),
    ("gift", "подарки", false, "подарок, подарки, премия", "income"),
    ("other_income", "прочие доходы", true, "прочее, другое", "income");

-- Создаем таблицу для доходов
CREATE TABLE income(
    id integer primary key,
    amount integer,
    created datetime,
    category_codename varchar(255),
    raw_text text,
    FOREIGN KEY(category_codename) REFERENCES category(codename)
);
