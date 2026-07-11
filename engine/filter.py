from data.coin import Coin
from config.settings import *
from engine.mode import ScanMode


class FilterEngine:

    def __init__(self):
        self.mode = ScanMode()

    def age_minutes(self, age):

        if age == "Unknown":
            return 999999

        try:
            value = int(age.split()[0])
        except:
            return 999999

        if "Second" in age:
            return 0

        if "Minute" in age:
            return value

        if "Hour" in age:
            return value * 60

        if "Day" in age:
            return value * 1440

        return 999999

    def is_valid(self, coin):

        if coin["chain"] != TARGET_CHAIN:
            return False

        if coin["liquidity"] < MIN_LIQUIDITY:
            return False

        if coin["volume"] < MIN_VOLUME:
            return False

        marketcap = coin.get("marketcap", 0)

        if marketcap < MIN_MARKET_CAP:
            return False

        if marketcap > MAX_MARKET_CAP:
            return False

        if coin["fdv"] < MIN_FDV:
            return False

        age = self.age_minutes(coin["age"])

        if age > self.mode.max_age():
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
