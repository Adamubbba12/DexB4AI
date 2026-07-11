import requests


class Helius:

    def __init__(self):

        self.api_key = "a83ab694-cceb-4f8f-8119-347e849c8c7c"

        self.rpc = (
            f"https://mainnet.helius-rpc.com/?api-key={self.api_key}"
        )

    def test_connection(self):

        payload = {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "getSlot"
        }

        try:

            response = requests.post(
                self.rpc,
                json=payload,
                timeout=15
            )

            print(f"Helius Status : {response.status_code}")

            if response.status_code == 200:
                print("Helius Connected Successfully!")
                return True

        except Exception as e:
            print(e)

        print("Helius Connection Failed.")
        return False

    def get_signatures(self, wallet, limit=20):

        payload = {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "getSignaturesForAddress",
            "params": [
                wallet,
                {
                    "limit": limit
                }
            ]
        }

        try:

            response = requests.post(
                self.rpc,
                json=payload,
                timeout=20
            )

            if response.status_code != 200:
                return []

            result = response.json()

            return result.get("result", [])

        except:
            return []

    def get_transaction(self, signature):

        payload = {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "getTransaction",
            "params": [
                signature,
                {
                    "encoding": "jsonParsed",
                    "maxSupportedTransactionVersion": 0
                }
            ]
        }

        try:

            response = requests.post(
                self.rpc,
                json=payload,
                timeout=20
            )

            if response.status_code != 200:
                return None

            result = response.json()

            return result.get("result")

        except:
            return None
