from unittest.mock import MagicMock

from bot.orders import OrderService


def test_market_order_calls_client():

    service = OrderService()

    service.client.create_order = (
        MagicMock(
            return_value={
                "status": "FILLED"
            }
        )
    )

    response = (
        service.place_market_order(
            "BTCUSDT",
            "BUY",
            0.001
        )
    )

    assert (
        response["status"]
        == "FILLED"
    )


def test_limit_order_calls_client():

    service = OrderService()

    service.client.create_order = (
        MagicMock(
            return_value={
                "status": "NEW"
            }
        )
    )

    response = (
        service.place_limit_order(
            "BTCUSDT",
            "SELL",
            0.001,
            100000
        )
    )

    assert (
        response["status"]
        == "NEW"
    )