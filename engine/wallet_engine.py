"""
engine/wallet_engine.py
DexB4AI Wallet Engine
"""

from wallet.collector import WalletCollector
from wallet.buyer_detector import BuyerDetector
from wallet.history import WalletHistory


class WalletEngine:

    def __init__(self):
        self.collector = WalletCollector()
        self.detector = BuyerDetector()
        self.history = WalletHistory()

    def run(self):

        collected = self.collector.collect()

        events = []

        for wallet, txs in collected.items():

            if not isinstance(txs, list):
                continue

            self.history.add(wallet, txs)

            for tx in txs:

                event = dict(tx)
                event["wallet"] = wallet

                events.append(event)

        return self.detector.detect(events)

    def wallet_summary(self, wallet):
        return self.history.summary(wallet)


if __name__ == "__main__":

    engine = WalletEngine()

    print(engine.run())

    for wallet in engine.collector.loader.load():
        print(engine.wallet_summary(wallet))
