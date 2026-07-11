"""
services/dexscreener.py
DexB4AI DexScreener Client
"""

import requests


class DexScreenerClient:

    BASE_URL = "https://api.dexscreener.com/latest/dex/tokens"

    def get_token(self, mint):

        result = {
            "mint": mint,
            "found": False,
            "dex": None,
            "pair": None,
            "price_usd": 0,
            "market_cap": 0,
            "fdv": 0,
            "liquidity_usd": 0,
            "volume_24h": 0,
            "chain": None,
        }

        try:

            response = requests.get(
                f"{self.BASE_URL}/{mint}",
                timeout=15,
            )

            response.raise_for_status()

            data = response.json()

            pairs = data.get("pairs", [])

            if not pairs:
                return result

            pair = max(
                pairs,
                key=lambda p: float(
                    p.get("liquidity", {}).get("usd", 0) or 0
                ),
            )

            result["found"] = True
            result["dex"] = pair.get("dexId")
            result["pair"] = pair.get("pairAddress")
            result["chain"] = pair.get("chainId")
            result["price_usd"] = pair.get("priceUsd")
            result["market_cap"] = pair.get("marketCap", 0)
            result["fdv"] = pair.get("fdv", 0)
            result["liquidity_usd"] = pair.get(
                "liquidity",
                {},
            ).get("usd", 0)
            result["volume_24h"] = pair.get(
                "volume",
                {},
            ).get("h24", 0)

        except Exception as err:

            result["error"] = str(err)

        return result


if __name__ == "__main__":

    client = DexScreenerClient()

    mint = input("Mint: ").strip()

    print(client.get_token(mint))
