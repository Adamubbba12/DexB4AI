import requests

from helius.config import Helius_RPC


class HeliusClient:

    def __init__(self):

        self.url = Helius_RPC

    def rpc(self, method, params=None):

        payload = {
            "jsonrpc": "2.0",
            "id": 1,
            "method": method,
            "params": params or []
        }

        try:

            response = requests.post(
                self.url,
                json=payload,
                timeout=10
            )

            return response.json()

        except Exception as e:

            print("Helius Error:", e)

            return None
