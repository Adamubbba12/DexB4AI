"""
wallet/filter.py
"""

from config.settings import (
    MIN_LIQUIDITY,
    MIN_MARKET_CAP,
    MAX_MARKET_CAP,
)


class WalletFilter:

    def is_valid(self, token):

        liquidity = token.get("liquidity", 0)
        market_cap = token.get("market_cap", 0)

        if liquidity < MIN_LIQUIDITY:
            return False

        if market_cap < MIN_MARKET_CAP:
            return False

        if market_cap > MAX_MARKET_CAP:
            return False

        return True
