import pytest
from unittest.mock import Mock
from data import DATA_BASE_BUNS, DATA_BASE_INGREDIENTS

@pytest.fixture
def mock_bun():
    bun = Mock()
    bun.get_name.return_value = "Булочка"
    bun.get_price.return_value = 100
    return bun

@pytest.fixture
def mock_ingredient():
    ingredient = Mock()
    ingredient.get_name.return_value = "Котлета"
    ingredient.get_price.return_value = 200
    ingredient.get_type.return_value = "FILLING"
    return ingredient

@pytest.fixture
def mock_buns():
    buns = []
    for name, price in DATA_BASE_BUNS:
        bun = Mock()
        bun.get_name.return_value = name
        bun.get_price.return_value = price
        buns.append(bun)
    return buns

@pytest.fixture
def mock_ingredients():
    ingredients = []
    for ingredient_type, name, price in DATA_BASE_INGREDIENTS:
        ingredient = Mock()
        ingredient.get_type.return_value = ingredient_type
        ingredient.get_name.return_value = name
        ingredient.get_price.return_value = price
        ingredients.append(ingredient)
    return ingredients
