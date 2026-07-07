import requests


class DexScreener:

    def get_pairs(self):

        url = "https://api.dexscreener.com/latest/dex/search?q=SOL"

        response = requests.get(url)

        if response.status_code == 200:
            return response.json()

        return None
