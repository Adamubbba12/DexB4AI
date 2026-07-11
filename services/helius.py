"""
services/helius.py
DexB4AI Helius Client
"""

import time
import requests

from config.api import (
    HELIUS_API_KEY,
    HELIUS_BASE_URL,
    REQUEST_TIMEOUT,
    MAX_RETRIES,
    RETRY_DELAY,
)


class HeliusClient:

    def __init__(self):
        self.api_key = HELIUS_API_KEY
        self.base_url = HELIUS_BASE_URL.rstrip("/")

    def _request(self, endpoint, params=None):

        params = params or {}
        params["api-key"] = self.api_key

        last_error = None

        for attempt in range(1, MAX_RETRIES + 1):

            try:

                response = requests.get(
                    f"{self.base_url}/{endpoint}",
                    params=params,
                    timeout=REQUEST_TIMEOUT,
                )

                response.raise_for_status()

                return response.json()

            except (
                requests.exceptions.Timeout,
                requests.exceptions.ConnectionError,
                requests.exceptions.HTTPError,
            ) as err:

                last_error = err

                print(
                    f"[Helius] Attempt "
                    f"{attempt}/{MAX_RETRIES} failed: {err}"
                )

                if attempt < MAX_RETRIES:
                    time.sleep(RETRY_DELAY)

        raise last_error

    def get_transactions(self, address, limit=100):

        return self._request(
            f"addresses/{address}/transactions",
            {
                "limit": limit,
            },
        )

    def get_assets(self, address):

        return self._request(
            f"addresses/{address}/balances"
        )

    def get_token_metadata(self, mint):
        """
        Legacy endpoint removed by Helius.
        TODO: migrate to DAS API.
        """
        return {}


if __name__ == "__main__":

    print("DexB4AI Helius Client Ready")
