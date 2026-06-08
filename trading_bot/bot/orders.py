# bot/orders.py

import logging

from bot.client import BinanceClient
from bot.logging_config import setup_logger

logger = setup_logger()

# Market Order Logger
market_logger = logging.getLogger("market_orders")

if not market_logger.handlers:

    market_handler = logging.FileHandler(
        "logs/market_orders.log"
    )

    market_logger.addHandler(
        market_handler
    )

    market_logger.setLevel(
        logging.INFO
    )


# Limit Order Logger
limit_logger = logging.getLogger("limit_orders")

if not limit_logger.handlers:

    limit_handler = logging.FileHandler(
        "logs/limit_orders.log"
    )

    limit_logger.addHandler(
        limit_handler
    )

    limit_logger.setLevel(
        logging.INFO
    )


class OrderService:

    def __init__(self):

        self.client = BinanceClient()

    def place_market_order(
        self,
        symbol: str,
        side: str,
        quantity: float
    ):

        try:

            market_logger.info(
                f"MARKET ORDER REQUEST | "
                f"symbol={symbol} "
                f"side={side} "
                f"quantity={quantity}"
            )

            response = self.client.create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )

            market_logger.info(
                f"MARKET ORDER RESPONSE | "
                f"{response}"
            )

            return response

        except Exception as e:

            market_logger.error(
                f"MARKET ORDER FAILED | {e}"
            )

            logger.error(
                f"MARKET ORDER FAILED | {e}"
            )

            raise

    def place_limit_order(
        self,
        symbol: str,
        side: str,
        quantity: float,
        price: float
    ):

        try:

            limit_logger.info(
                f"LIMIT ORDER REQUEST | "
                f"symbol={symbol} "
                f"side={side} "
                f"quantity={quantity} "
                f"price={price}"
            )

            response = self.client.create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )

            limit_logger.info(
                f"LIMIT ORDER RESPONSE | "
                f"{response}"
            )

            return response

        except Exception as e:

            limit_logger.error(
                f"LIMIT ORDER FAILED | {e}"
            )

            logger.error(
                f"LIMIT ORDER FAILED | {e}"
            )

            raise

    # BONUS FEATURE
    def place_stop_market_order(
        self,
        symbol: str,
        side: str,
        quantity: float,
        stop_price: float
    ):

        try:

            logger.info(
                f"STOP MARKET ORDER REQUEST | "
                f"symbol={symbol} "
                f"side={side} "
                f"quantity={quantity} "
                f"stop_price={stop_price}"
            )

            response = self.client.create_order(
                symbol=symbol,
                side=side,
                type="STOP_MARKET",
                quantity=quantity,
                stopPrice=stop_price
            )

            logger.info(
                f"STOP MARKET ORDER RESPONSE | "
                f"{response}"
            )

            return response

        except Exception as e:

            logger.error(
                f"STOP MARKET ORDER FAILED | {e}"
            )

            raise