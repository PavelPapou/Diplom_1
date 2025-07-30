from praktikum.database import Database
from data import DATA_BASE_BUNS, DATA_BASE_INGREDIENTS


class TestDatabase:

    def test_available_buns_true(self, mock_buns):
        db = Database()
        db.buns = mock_buns
        buns = db.available_buns()

        assert isinstance(buns, list)
        assert len(buns) == 3
        for i, (expected_name, expected_price) in enumerate(DATA_BASE_BUNS):
            assert buns[i].get_name() == expected_name
            assert buns[i].get_price() == expected_price


    def test_available_ingredients_true(self, mock_ingredients):
        db = Database()
        db.ingredients = mock_ingredients
        ingredients = db.available_ingredients()

        assert isinstance(ingredients, list)
        assert len(ingredients) == 6
        for i, (expected_type, expected_name, expected_price) in enumerate(DATA_BASE_INGREDIENTS):
            assert ingredients[i].get_type() == expected_type
            assert ingredients[i].get_name() == expected_name
            assert ingredients[i].get_price() == expected_price