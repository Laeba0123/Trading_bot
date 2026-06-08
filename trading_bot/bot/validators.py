
from bot.exceptions import ValidationError


def validate_symbol(symbol: str) -> str:

    symbol = symbol.upper().strip()

    if not symbol:
        raise ValidationError(
            "Symbol cannot be empty."
        )

    if not symbol.endswith("USDT"):
        raise ValidationError(
            "Only USDT-M symbols are supported."
        )

    return symbol


def validate_side(side: str) -> str:

    side = side.upper().strip()

    allowed = ["BUY", "SELL"]

    if side not in allowed:
        raise ValidationError(
            f"Side must be one of {allowed}"
        )

    return side


def validate_order_type(order_type: str) -> str:

    order_type = order_type.upper().strip()

    allowed = ["MARKET", "LIMIT"]

    if order_type not in allowed:
        raise ValidationError(
            f"Order type must be one of {allowed}"
        )

    return order_type


def validate_quantity(quantity) -> float:

    try:
        quantity = float(quantity)

    except Exception:
        raise ValidationError(
            "Quantity must be numeric."
        )

    if quantity <= 0:
        raise ValidationError(
            "Quantity must be greater than 0."
        )

    return quantity


def validate_price(price) -> float:

    try:
        price = float(price)

    except Exception:
        raise ValidationError(
            "Price must be numeric."
        )

    if price <= 0:
        raise ValidationError(
            "Price must be greater than 0."
        )

    return price