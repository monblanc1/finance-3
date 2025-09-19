create table budget(
    codename varchar(255) primary key,
    daily_limit integer
);

create table category(
    codename varchar(255) primary key,
    name varchar(255),
    is_base_expense boolean,
    aliases text,
    type varchar(10) default 'expense' -- 'expense' или 'income'
);

create table expense(
    id integer primary key,
    amount integer,
    created datetime,
    category_codename varchar(255),
    raw_text text,
    FOREIGN KEY(category_codename) REFERENCES category(codename)
);

create table income(
    id integer primary key,
    amount integer,
    created datetime,
    category_codename varchar(255),
    raw_text text,
    FOREIGN KEY(category_codename) REFERENCES category(codename)
);

insert into category (codename, name, is_base_expense, aliases, type)
values
    ("products", "продукты", true, "еда", "expense"),
    ("coffee", "кофе", true, "", "expense"),
    ("dinner", "обед", true, "столовая, ланч, бизнес-ланч, бизнес ланч", "expense"),
    ("cafe", "кафе", true, "ресторан, рест, мак, макдональдс, макдак, kfc, ilpatio, il patio", "expense"),
    ("transport", "общ. транспорт", false, "метро, автобус, metro", "expense"),
    ("taxi", "такси", false, "яндекс такси, yandex taxi", "expense"),
    ("phone", "телефон", false, "теле2, связь", "expense"),
    ("books", "книги", false, "литература, литра, лит-ра", "expense"),
    ("internet", "интернет", false, "инет, inet", "expense"),
    ("subscriptions", "подписки", false, "подписка", "expense"),
    ("other", "прочее", true, "", "expense"),
    -- Категории доходов
    ("salary", "зарплата", true, "зарплата, оклад, зп", "income"),
    ("freelance", "фриланс", false, "фриланс, подработка, заказ", "income"),
    ("investments", "инвестиции", false, "дивиденды, проценты, инвестиции", "income"),
    ("business", "бизнес", false, "бизнес, продажи, доход", "income"),
    ("gift", "подарки", false, "подарок, подарки, премия", "income"),
    ("other_income", "прочие доходы", true, "прочее, другое", "income");

insert into budget(codename, daily_limit) values ('base', 500);
