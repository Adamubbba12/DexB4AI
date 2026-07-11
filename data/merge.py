from data.age import TokenAge


class Merge:

    def __init__(self):
        self.age = TokenAge()

    def merge(self, dex_coin, bird_coin=None):

        coin = dex_coin.copy()

        sources = ["DexScreener"]

        created_at = coin.get("pairCreatedAt")

        if bird_coin:

            sources.append("BirdEye")

            if bird_coin.get("createdAt"):
                created_at = bird_coin.get("createdAt")

            coin["marketcap"] = bird_coin.get(
                "marketCap",
                coin.get("marketcap", 0)
            )

            coin["website"] = (
                bird_coin.get("website")
                or coin.get("website", "N/A")
            )

            coin["twitter"] = (
                bird_coin.get("twitter")
                or coin.get("twitter", "N/A")
            )

            coin["telegram"] = (
                bird_coin.get("telegram")
                or coin.get("telegram", "N/A")
            )

            coin["logo"] = bird_coin.get(
                "logoURI",
                ""
            )

        coin["age"] = self.age.calculate(created_at)

        coin["sources"] = sources

        return coin
