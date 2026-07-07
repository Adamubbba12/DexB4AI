from registry.loader import WalletRegistry
from wallets.confidence import WalletConfidence


class WalletEngine:

    def __init__(self):

        self.registry = WalletRegistry()
        self.confidence = WalletConfidence()

    def analyze(self):

        elite = len(self.registry.get_wallets("elite"))
        whales = len(self.registry.get_wallets("whales"))
        smart = len(self.registry.get_wallets("smart_money"))
        kols = len(self.registry.get_wallets("kols"))
        developers = len(self.registry.get_wallets("developers"))

        confidence = self.confidence.calculate(
            elite,
            whales,
            smart,
            kols,
            developers
        )

        return {
            "confidence": confidence,
            "elite": elite,
            "whales": whales,
            "smart": smart,
            "kols": kols,
            "developers": developers
        }
