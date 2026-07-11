"""
wallet/analytics.py
DexB4AI Wallet Analytics
"""

from wallet.history import WalletHistory


class WalletAnalytics:

    def __init__(self):
        self.history = WalletHistory()

    def analyze(self, wallet):

        txs = self.history.get(wallet)

        buy_txs = [
            tx for tx in txs
            if tx.get("type") == "BUY"
        ]

        total_amount = sum(
            float(tx.get("amount", 0))
            for tx in buy_txs
        )

        unique_tokens = len(
            {
                tx.get("mint")
                for tx in buy_txs
                if tx.get("mint")
            }
        )

        avg_buy = (
            total_amount / len(buy_txs)
            if buy_txs else 0
        )

        activity_score = min(len(buy_txs) * 2, 100)

        return {
            "wallet": wallet,
            "transactions": len(txs),
            "buy_count": len(buy_txs),
            "unique_tokens": unique_tokens,
            "total_buy_amount": round(total_amount, 2),
            "average_buy_amount": round(avg_buy, 2),
            "activity_score": activity_score,
        }


if __name__ == "__main__":

    analytics = WalletAnalytics()

    history = WalletHistory()

    for wallet in history._history.keys():
        print(analytics.analyze(wallet))
