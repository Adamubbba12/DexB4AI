from data.helius import Helius
from wallet.registry import WalletRegistry


class WalletTracker:

    def __init__(self):

        self.helius = Helius()
        self.registry = WalletRegistry()

    def scan(self):

        print("[Wallet Engine] Scanning Smart Wallets...")

        found_tokens = set()

        for wallet in self.registry.wallets:

            try:

                signatures = self.helius.get_signatures(
                    wallet,
                    limit=10
                )

                if len(signatures) == 0:
                    continue

                # Transaction parsing
                # Za mu cika wannan a mataki na gaba.

            except Exception:

                continue

        return found_tokens
