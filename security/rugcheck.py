import requests


class RugCheck:

    BASE_URL = "https://api.rugcheck.xyz/v1"

    def get_report(self, address):

        url = f"{self.BASE_URL}/tokens/{address}/report"

        try:

            response = requests.get(url, timeout=10)

            if response.status_code != 200:
                return None

            return response.json()

        except Exception:
            return None
