"""
wallet/stats.py
"""


class WalletStats:

    def __init__(self):
        self.total_wallets = 0
        self.total_buys = 0
        self.total_sells = 0
        self.total_alerts = 0

    def reset(self):
        self.__init__()

    def as_dict(self):
        return {
            "wallets": self.total_wallets,
            "buys": self.total_buys,
            "sells": self.total_sells,
            "alerts": self.total_alerts,
        }
