from binance.client import Client
from binance.exceptions import BinanceAPIException

from tenacity import (
    retry,
    stop_after_attempt,
    wait_fixed
)

from bot.config import Settings
from bot.exceptions import (
    BinanceAPIError,
    NetworkError
)
from bot.logging_config import setup_logger

logger = setup_logger()


class BinanceClient:

    def __init__(self):

        self.client = Client(
            Settings.API_KEY,
            Settings.SECRET_KEY,
            testnet=True
        )

        # Binance Futures Testnet
        self.client.FUTURES_URL = (
            "https://testnet.binancefuture.com/fapi"
        )

    def ping(self):

        return self.client.futures_ping()

    def account_info(self):

        return self.client.futures_account()

    @retry(
        stop=stop_after_attempt(3),
        wait=wait_fixed(2),
        reraise=True
    )
    def create_order(self, **kwargs):

        try:

            logger.info(
                f"ORDER REQUEST | {kwargs}"
            )

            response = (
                self.client.futures_create_order(
                    **kwargs
                )
            )

            logger.info(
                f"ORDER RESPONSE | {response}"
            )

            return response

        except BinanceAPIException as e:

            logger.error(
                f"BINANCE API ERROR | {e}"
            )

            raise BinanceAPIError(str(e))

        except Exception as e:

            logger.error(
                f"NETWORK ERROR | {e}"
            )

            raise NetworkError(str(e))