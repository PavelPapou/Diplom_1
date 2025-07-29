import pytest
from unittest.mock import Mock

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