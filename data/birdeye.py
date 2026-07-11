import requests


class BirdEye:

    def __init__(self):

        self.api_key = "d96f03f2885b4d76bb3a6f10ddd83f4d"

        self.headers = {
            "X-API-KEY": self.api_key,
            "accept": "application/json"
        }

    def test_connection(self):

        url = "https://public-api.birdeye.so/defi/price?address=So11111111111111111111111111111111111111112"

        response = requests.get(url, headers=self.headers)

        print(f"BirdEye Status : {response.status_code}")

        if response.status_code == 200:
            print("BirdEye Connected Successfully!")
            return True

        print("BirdEye Connection Failed.")
        return False

    def get_token(self, address):

        url = f"https://public-api.birdeye.so/defi/token_overview?address={address}"

        response = requests.get(url, headers=self.headers)

        if response.status_code != 200:
            return None

        result = response.json().get("data", {})

        return {
            "marketCap": result.get("marketCap", 0),
            "website": result.get("website", "N/A"),
            "twitter": result.get("twitter", "N/A"),
            "telegram": result.get("telegram", "N/A"),
            "logoURI": result.get("logoURI", ""),
            "createdAt": result.get("createdAt"),
            "raw": result
        }
