class Normalizer:

    def normalize(self, pair):

        coin = {}

        coin["name"] = pair["baseToken"]["name"]
        coin["symbol"] = pair["baseToken"]["symbol"]
        coin["chain"] = pair["chainId"]

        coin["price"] = pair.get("priceUsd", 0)

        coin["liquidity"] = pair.get("liquidity", {}).get("usd", 0)

        coin["volume"] = pair.get("volume", {}).get("h24", 0)

        coin["fdv"] = pair.get("fdv", 0)

        coin["contract"] = pair["baseToken"]["address"]

        coin["age"] = "Unknown"

        coin["website"] = "N/A"

        coin["twitter"] = "N/A"

        coin["telegram"] = "N/A"

        coin["dex"] = pair.get("dexId", "Unknown")

        coin["sources"] = []

        return coin
