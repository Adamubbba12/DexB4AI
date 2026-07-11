"""
wallet/collector.py
DexB4AI Wallet Collector
"""

from wallet.loader import WalletLoader
from wallet.parser import WalletParser
from wallet.cache import MemoryCache
from wallet.logger import logger

from services.helius import HeliusClient


class WalletCollector:

    def __init__(self):

        self.loader = WalletLoader()
        self.parser = WalletParser()
        self.helius = HeliusClient()
        self.cache = MemoryCache(ttl=60)

    def collect(self):

        results = {}

        wallets = self.loader.load()

        logger.info(f"Loaded {len(wallets)} wallets")

        for wallet in wallets:

            cached = self.cache.get(wallet)

            if cached is not None:

                results[wallet] = cached
                logger.info(f"Cache hit: {wallet}")

                continue

            try:

                txs = self.helius.get_transactions(
                    wallet,
                    limit=100,
                )

                parsed = self.parser.parse_transactions(txs)

                self.cache.set(wallet, parsed)

                results[wallet] = parsed

                logger.info(f"Collected {wallet}")

            except Exception as err:

                logger.error(
                    f"Failed {wallet}: {err}"
                )

                results[wallet] = []

                # Continue with the next wallet
                continue

        return results


if __name__ == "__main__":

    collector = WalletCollector()

    from pprint import pprint

    pprint(collector.collect())
