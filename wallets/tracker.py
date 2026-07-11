from wallets.registry import SMART_WALLETS


class WalletTracker:

    def __init__(self):
        self.wallets = SMART_WALLETS

    def check(self, coin):

        result = {
            "tracked": False,
            "count": 0,
            "wallets": []
        }

        # Placeholder
        # Za mu haɗa BirdEye/Helius API a mataki na gaba
        # Domin bincika ko wallets sun sayi coin.

        return result
