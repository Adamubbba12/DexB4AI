from registry.wallets import WALLETS
from registry.stats import WALLET_STATS


class WalletRegistry:

    def get_wallets(self, category):

        return WALLETS.get(category, [])

    def get_stats(self, address):

        return WALLET_STATS.get(address, None)

    def total_wallets(self):

        total = 0

        for wallets in WALLETS.values():
            total += len(wallets)

        return total
