"""Работа с категориями расходов"""
from typing import Dict, List, NamedTuple

import db


class Category(NamedTuple):
    """Структура категории"""
    codename: str
    name: str
    is_base_expense: bool
    aliases: List[str]
    type: str


class Categories:
    def __init__(self):
        self._categories = self._load_categories()

    def _load_categories(self) -> List[Category]:
        """Возвращает справочник категорий расходов из БД"""
        categories = db.fetchall(
            "category", "codename name is_base_expense aliases type".split()
        )
        categories = self._fill_aliases(categories)
        return categories

    def _fill_aliases(self, categories: List[Dict]) -> List[Category]:
        """Заполняет по каждой категории aliases, то есть возможные
        названия этой категории, которые можем писать в тексте сообщения.
        Например, категория «кафе» может быть написана как cafe,
        ресторан и тд."""
        categories_result = []
        for index, category in enumerate(categories):
            aliases = category["aliases"].split(",")
            aliases = list(filter(None, map(str.strip, aliases)))
            aliases.append(category["codename"])
            aliases.append(category["name"])
            categories_result.append(Category(
                codename=category['codename'],
                name=category['name'],
                is_base_expense=category['is_base_expense'],
                aliases=aliases,
                type=category.get('type', 'expense')
            ))
        return categories_result

    def get_all_categories(self) -> List[Dict]:
        """Возвращает справочник категорий."""
        return self._categories

    def get_category(self, category_name: str, category_type: str = 'expense') -> Category:
        """Возвращает категорию по одному из её алиасов."""
        finded = None
        other_category = None
        
        # Словарь для поиска по ключевым словам
        keyword_mapping = {
            'expense': {
                'такси': 'taxi',
                'продукты': 'products', 
                'еда': 'products',
                'кофе': 'coffee',
                'обед': 'dinner',
                'кафе': 'cafe',
                'ресторан': 'cafe',
                'транспорт': 'transport',
                'метро': 'transport',
                'телефон': 'phone',
                'книги': 'books',
                'интернет': 'internet',
                'подписки': 'subscriptions'
            },
            'income': {
                'зарплата': 'salary',
                'зп': 'salary',
                'оклад': 'salary',
                'фриланс': 'freelance',
                'подработка': 'freelance',
                'инвестиции': 'investments',
                'дивиденды': 'investments',
                'бизнес': 'business',
                'подарки': 'gift',
                'подарок': 'gift',
                'премия': 'gift'
            }
        }
        
        # Сначала ищем по ключевым словам
        if category_type in keyword_mapping:
            for keyword, codename in keyword_mapping[category_type].items():
                if keyword in category_name.lower():
                    for category in self._categories:
                        if category.type == category_type and category.codename == codename:
                            return category
        
        # Если не нашли по ключевым словам, ищем по алиасам
        for category in self._categories:
            if category.type != category_type:
                continue
            if category.codename == f"other{'income' if category_type == 'income' else ''}":
                other_category = category
            for alias in category.aliases:
                if category_name.lower() in alias.lower() or alias.lower() in category_name.lower():
                    finded = category
                    break
            if finded:
                break
        
        if not finded:
            finded = other_category
        return finded

    def get_categories_by_type(self, category_type: str) -> List[Category]:
        """Возвращает категории по типу (expense или income)"""
        return [cat for cat in self._categories if cat.type == category_type]
