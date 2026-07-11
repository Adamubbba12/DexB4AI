from wallet.database import WalletDatabase
from wallet.registry import WalletRegistry


class WalletLoader:

    def __init__(self):

        self.database = WalletDatabase()
        self.registry = WalletRegistry()

    def load(self):

        wallets = []

        # Core wallets (ba a cire su)
        wallets.extend(self.registry.wallets)

        # Dynamic wallets
        for wallet in self.database.load():

            if wallet not in wallets:
                wallets.append(wallet)

        return wallets
