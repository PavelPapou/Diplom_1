from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING

DATA_BUN = [
    {"Хачапури", 50},
    { "Шоти", 40},
]

DATA_BURGER = [
    {"ingredient": "Сыр", "price": 10},
    {"ingredient": "Помидор", "price": 5},
    {"ingredient": "Огурец", "price": 5},
]

DATA_INGREDIENTS = [
    {"ingredient_type": INGREDIENT_TYPE_SAUCE, "ingredient": "Сыр", "price": 20},
    {"ingredient_type": INGREDIENT_TYPE_FILLING, "ingredient": "Помидор", "price": 30},
    {"ingredient_type": INGREDIENT_TYPE_FILLING, "ingredient": "Огурец", "price": 15}
]

DATA_BASE_BUNS = [
        ("black bun", 100),
        ("white bun", 200),
        ("red bun", 300),
]

DATA_BASE_INGREDIENTS = [
            (INGREDIENT_TYPE_SAUCE, "hot sauce", 100),
            (INGREDIENT_TYPE_SAUCE, "sour cream", 200),
            (INGREDIENT_TYPE_SAUCE, "chili sauce", 300),
            (INGREDIENT_TYPE_FILLING, "cutlet", 100),
            (INGREDIENT_TYPE_FILLING, "dinosaur", 200),
            (INGREDIENT_TYPE_FILLING, "sausage", 300),
        ]