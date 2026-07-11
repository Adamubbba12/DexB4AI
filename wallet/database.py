import json
import os


class WalletDatabase:

    def __init__(self):

        self.file = "wallet/wallets.json"

        if not os.path.exists(self.file):

            with open(self.file, "w") as f:

                json.dump([], f)

    def load(self):

        with open(self.file, "r") as f:

            return json.load(f)

    def save(self, wallets):

        with open(self.file, "w") as f:

            json.dump(wallets, f, indent=4)

    def add(self, wallet):

        wallets = self.load()

        if wallet not in wallets:

            wallets.append(wallet)

            self.save(wallets)

    def remove(self, wallet):

        wallets = self.load()

        if wallet in wallets:

            wallets.remove(wallet)

            self.save(wallets)

    def count(self):

        return len(self.load())
