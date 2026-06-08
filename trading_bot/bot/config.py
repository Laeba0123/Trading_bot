# bot/config.py

import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    API_KEY = os.getenv("BINANCE_API_KEY")
    SECRET_KEY = os.getenv("BINANCE_SECRET_KEY")

    TESTNET_URL = "https://testnet.binancefuture.com"

    @classmethod
    def validate(cls):

        if not cls.API_KEY:
            raise ValueError(
                "BINANCE_API_KEY not found in .env"
            )

        if not cls.SECRET_KEY:
            raise ValueError(
                "BINANCE_SECRET_KEY not found in .env"
            )


Settings.validate()