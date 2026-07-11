"""
engine/wallet_pipeline.py
DexB4AI Wallet Pipeline
"""

from engine.wallet_engine import WalletEngine


class WalletPipeline:

    def __init__(self):
        self.engine = WalletEngine()

    def run(self):
        """
        Main pipeline entry point.
        """
        alerts = self.engine.run()

        if not alerts:
            return []

        return alerts

    # Backward compatibility
    def process(self):
        return self.run()


if __name__ == "__main__":

    pipeline = WalletPipeline()

    result = pipeline.run()

    from pprint import pprint

    pprint(result)
