"""
wallet/registry.py
"""


class WalletRegistry:

    def __init__(self):

        self.wallets = [
            "EPo8VRodnxpnfCoTq1BqSgXLde5XbncaxP8oZz1dZwLV",
            "4eYGFTPJ4FPPYmwLECHifbDznNTHabbMj9wDVHSK7q1j",
            "FH5HjZvWREJC8C4aAL348UQp48fh2CZxDncLCpEwnuo2",
            "2vvw3cSwibzGD6SgW9QzRaBdmjkYrvs218DUy6VWpump",
        ]

    def all(self):
        return self.wallets

    def add(self, wallet):
        if wallet not in self.wallets:
            self.wallets.append(wallet)

    def remove(self, wallet):
        if wallet in self.wallets:
            self.wallets.remove(wallet)
