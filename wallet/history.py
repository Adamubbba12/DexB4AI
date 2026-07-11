"""
wallet/history.py
DexB4AI Wallet History
"""

from collections import defaultdict


class WalletHistory:

    def __init__(self):
        self._history = defaultdict(list)

    def add(self, wallet, transactions):

        if not transactions:
            return

        self._history[wallet].extend(transactions)

    def get(self, wallet):
        return self._history.get(wallet, [])

    def total_transactions(self, wallet):
        return len(self.get(wallet))

    def total_buys(self, wallet):
        return sum(
            1 for tx in self.get(wallet)
            if tx.get("type") == "BUY"
        )

    def unique_tokens(self, wallet):
        return len(
            {
                tx.get("mint")
                for tx in self.get(wallet)
                if tx.get("mint")
            }
        )

    def summary(self, wallet):

        return {
            "wallet": wallet,
            "transactions": self.total_transactions(wallet),
            "buys": self.total_buys(wallet),
            "unique_tokens": self.unique_tokens(wallet),
        }


if __name__ == "__main__":

    history = WalletHistory()

    history.add(
        "wallet1",
        [
            {
                "type": "BUY",
                "mint": "TOKEN_A",
            },
            {
                "type": "BUY",
                "mint": "TOKEN_B",
            },
            {
                "type": "BUY",
                "mint": "TOKEN_A",
            },
        ],
    )

    print(history.summary("wallet1"))
