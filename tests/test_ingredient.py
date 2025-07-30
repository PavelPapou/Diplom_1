import pytest
from praktikum.ingredient import Ingredient
from data import DATA_INGREDIENTS

class TestIngredient:
    
    @pytest.mark.parametrize("ingredient_type, name, price", DATA_INGREDIENTS)
    def test_get_price_ingredient_true(self, ingredient_type, name, price):
        burger = Ingredient(ingredient_type, name, price)
        assert burger.get_price() == price

    @pytest.mark.parametrize("ingredient_type, name, price", DATA_INGREDIENTS)
    def test_get_name_ingredient_true(self, ingredient_type, name, price):
        burger = Ingredient(ingredient_type, name, price)
        assert burger.get_name() == name

    @pytest.mark.parametrize("ingredient_type, name, price", DATA_INGREDIENTS)
    def test_get_type_ingredient_true(self, ingredient_type, name, price):
        burger = Ingredient(ingredient_type, name, price)
        assert burger.get_type() == ingredient_type