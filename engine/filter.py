from data.coin import Coin
from config.settings import *


class FilterEngine:

    def is_valid(self, coin):

        if coin["chain"] != TARGET_CHAIN:
            return False

        if coin["liquidity"] < MIN_LIQUIDITY:
            return False

        if coin["volume"] < MIN_VOLUME:
            return False

        if coin["fdv"] < MIN_FDV:
            return False

        return True

    def build_coin(self, coin):

        return Coin(
            name=coin["name"],
            symbol=coin["symbol"],
            chain=coin["chain"],
            price=coin["price"],
            liquidity=coin["liquidity"],
            volume=coin["volume"],
            fdv=coin["fdv"],
            marketcap=coin.get("marketcap", 0),
            contract=coin["contract"],
            dex=coin["dex"],
            age=coin["age"],
            website=coin.get("website", "N/A"),
            twitter=coin.get("twitter", "N/A"),
            telegram=coin.get("telegram", "N/A"),
            sources=coin["sources"]
        )
