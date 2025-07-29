from praktikum.burger import Burger
from data import DATA_INGREDIENTS

class TestBurger:
    
    def test_set_buns_true(self, mock_bun):
        burger = Burger()
        burger.set_buns(mock_bun)
        assert burger.bun == mock_bun

    def test_add_ingredient(self, mock_ingredient):
        burger = Burger()
        burger.add_ingredient(mock_ingredient)
        assert mock_ingredient in burger.ingredients

    
    def test_remove_ingredient(self, mock_ingredient):
        burger = Burger()
        burger.add_ingredient(mock_ingredient)
        burger.remove_ingredient(0)
        assert len(burger.ingredients) == 0

    def test_move_ingredient(self):
        burger = Burger()
        ingredient1 = DATA_INGREDIENTS[0]["ingredient"]
        ingredient2 = DATA_INGREDIENTS[1]["ingredient"]
        burger.add_ingredient(ingredient1)
        burger.add_ingredient(ingredient2)
        burger.move_ingredient(0, 1)
        assert burger.ingredients[1] == ingredient1
        assert burger.ingredients[0] == ingredient2
      
    def test_get_price_true(self, mock_bun, mock_ingredient):
        burger = Burger()
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient)
        expected_price = mock_bun.get_price() * 2 + mock_ingredient.get_price()
        assert burger.get_price() == expected_price


    def test_get_receipt(self, mock_bun, mock_ingredient):
        burger = Burger()
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient)
        expected_receipt = (
            f'(==== {mock_bun.get_name()} ====)\n'
            f'= {mock_ingredient.get_type().lower()} {mock_ingredient.get_name()} =\n'
            f'(==== {mock_bun.get_name()} ====)\n'
            f'\nPrice: {burger.get_price()}'
        )
        assert burger.get_receipt() == expected_receipt