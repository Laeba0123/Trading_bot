import pytest

# 1. Import your custom exception
from bot.exceptions import ValidationError 
from bot.validators import (
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price
)


def test_valid_buy_side():
    assert validate_side("BUY") == "BUY"


def test_valid_sell_side():
    assert validate_side("sell") == "SELL"


def test_invalid_side():
    # 2. Change ValueError to ValidationError
    with pytest.raises(ValidationError):
        validate_side("HOLD")


def test_valid_market_order():
    assert validate_order_type("MARKET") == "MARKET"


def test_valid_limit_order():
    assert validate_order_type("LIMIT") == "LIMIT"


def test_invalid_order_type():
    # 2. Change ValueError to ValidationError
    with pytest.raises(ValidationError):
        validate_order_type("RANDOM")


def test_valid_quantity():
    assert validate_quantity(1) == 1


def test_invalid_quantity():
    # 2. Change ValueError to ValidationError
    with pytest.raises(ValidationError):
        validate_quantity(0)


def test_valid_price():
    assert validate_price(100000) == 100000


def test_invalid_price():
    # 2. Change ValueError to ValidationError
    with pytest.raises(ValidationError):
        validate_price(-1)