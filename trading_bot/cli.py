# cli.py

from typing import Optional

import typer

from bot.orders import OrderService
from bot.validators import (
    validate_symbol,
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price
)
from bot.exceptions import (
    ValidationError,
    BinanceAPIError,
    NetworkError
)

app = typer.Typer(
    help="Binance Futures Testnet Trading Bot"
)

service = OrderService()


@app.command()
def order(
    symbol: str = typer.Option(
        ...,
        help="Trading symbol (e.g. BTCUSDT)"
    ),
    side: str = typer.Option(
        ...,
        help="BUY or SELL"
    ),
    order_type: str = typer.Option(
        ...,
        help="MARKET or LIMIT"
    ),
    quantity: float = typer.Option(
        ...,
        help="Order quantity"
    ),
    price: Optional[float] = typer.Option(
        None,
        help="Required for LIMIT orders"
    )
):
    """
    Place an order on Binance Futures Testnet.
    """

    try:

        symbol = validate_symbol(symbol)

        side = validate_side(side)

        order_type = validate_order_type(order_type)

        quantity = validate_quantity(quantity)

        if order_type == "LIMIT":

            if price is None:
                raise ValidationError(
                    "Price is required for LIMIT orders."
                )

            price = validate_price(price)


        print("\nORDER REQUEST")
        print("-" * 40)

        print(f"Symbol      : {symbol}")
        print(f"Side        : {side}")
        print(f"Type        : {order_type}")
        print(f"Quantity    : {quantity}")

        if price:
            print(f"Price       : {price}")

        # =========================
        # Service Layer
        # =========================

        if order_type == "MARKET":

            response = service.place_market_order(
                symbol=symbol,
                side=side,
                quantity=quantity
            )

        else:

            assert price is not None, "Price must be provided for LIMIT orders."

            response = service.place_limit_order(
                symbol=symbol,
                side=side,
                quantity=quantity,
                price=price
            )


        print("\nORDER RESPONSE")
        print("-" * 40)

        print(
            f"Order ID    : "
            f"{response.get('orderId')}"
        )

        print(
            f"Status      : "
            f"{response.get('status')}"
        )

        print(
            f"ExecutedQty : "
            f"{response.get('executedQty')}"
        )

        if response.get("avgPrice"):

            print(
                f"Avg Price   : "
                f"{response.get('avgPrice')}"
            )

        print("\nSUCCESS: Order submitted.")

    except ValidationError as e:

        print(
            f"\nVALIDATION ERROR: {e}"
        )

    except BinanceAPIError as e:

        print(
            f"\nBINANCE API ERROR: {e}"
        )

    except NetworkError as e:

        print(
            f"\nNETWORK ERROR: {e}"
        )

    except Exception as e:

        print(
            f"\nUNEXPECTED ERROR: {e}"
        )


@app.command()
def health_check():
    """
    Check Binance Futures Testnet connectivity.
    """

    try:

        service.client.ping()

        print(
            "SUCCESS: Connected to Binance Futures Testnet."
        )

    except Exception as e:

        print(
            f"Connection failed: {e}"
        )


@app.command()
def version():
    """
    Display application version.
    """

    print(
        "Trading Bot v1.0"
    )


if __name__ == "__main__":
    app()