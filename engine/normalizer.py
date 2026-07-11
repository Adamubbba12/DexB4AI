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

        coin["marketcap"] = pair.get("marketCap", 0)

        coin["contract"] = pair["baseToken"]["address"]

        coin["dex"] = pair.get("dexId", "Unknown")

        # Sabon abu
        coin["pairCreatedAt"] = pair.get("pairCreatedAt")

        info = pair.get("info", {})

        websites = info.get("websites", [])
        socials = info.get("socials", [])

        coin["website"] = (
            websites[0]["url"]
            if websites else "N/A"
        )

        coin["twitter"] = "N/A"
        coin["telegram"] = "N/A"

        for social in socials:

            if social.get("type") == "twitter":
                coin["twitter"] = social.get("url")

            elif social.get("type") == "telegram":
                coin["telegram"] = social.get("url")

        coin["age"] = "Unknown"

        coin["sources"] = []

        return coin
