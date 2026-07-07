class Merge:

    def merge(self, dex_coin, bird_coin=None):

        coin = dex_coin.copy()

        sources = ["DexScreener"]

        if bird_coin:

            sources.append("BirdEye")

            coin["age"] = bird_coin.get(
                "age",
                coin.get("age", "Unknown")
            )

            coin["marketcap"] = bird_coin.get(
                "marketCap",
                bird_coin.get("mc", coin.get("marketcap", 0))
            )

            coin["website"] = bird_coin.get(
                "website",
                "N/A"
            )

            coin["twitter"] = bird_coin.get(
                "twitter",
                "N/A"
            )

            coin["telegram"] = bird_coin.get(
                "telegram",
                "N/A"
            )

            coin["logo"] = bird_coin.get(
                "logoURI",
                ""
            )

        coin["sources"] = sources

        return coin
