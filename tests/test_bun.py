import pytest
from praktikum.bun import Bun
from data import DATA_BUN

class TestBun:
    
    @pytest.mark.parametrize("name, price", DATA_BUN)
    def test_bun_name_true(self, name, price):
        burger = Bun(name, price)
        assert burger.get_name() == name

    @pytest.mark.parametrize("name, price", DATA_BUN)
    def test_bun_price_true(self, name, price):
        burger = Bun(name, price)
        assert burger.get_price() == price