import requests


class DexScreener:

    PROFILE_URL = "https://api.dexscreener.com/token-profiles/latest/v1"

    TOKEN_URL = "https://api.dexscreener.com/latest/dex/tokens/{}"

    def get_pairs(self):

        try:

            response = requests.get(self.PROFILE_URL, timeout=20)

            if response.status_code != 200:
                return {"pairs": []}

            profiles = response.json()

            pairs = []

            for profile in profiles:

                if profile.get("chainId") != "solana":
                    continue

                token = profile.get("tokenAddress")

                if not token:
                    continue

                detail = requests.get(
                    self.TOKEN_URL.format(token),
                    timeout=20
                )

                if detail.status_code != 200:
                    continue

                data = detail.json()

                if "pairs" not in data:
                    continue

                if len(data["pairs"]) == 0:
                    continue

                pair = data["pairs"][0]

                pairs.append(pair)

                if len(pairs) >= 30:
                    break

            return {
                "pairs": pairs
            }

        except Exception as e:

            print("DexScreener Error:", e)

            return {
                "pairs": []
            }
