# bot/exceptions.py

class ValidationError(Exception):
    """Raised when user input validation fails."""
    pass


class BinanceAPIError(Exception):
    """Raised when Binance API rejects a request."""
    pass


class NetworkError(Exception):
    """Raised when network communication fails."""
    pass