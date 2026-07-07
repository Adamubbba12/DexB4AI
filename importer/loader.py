from importer.validator import WalletValidator
from importer.duplicate import DuplicateChecker


class WalletLoader:

    def __init__(self):

        self.validator = WalletValidator()
        self.duplicate = DuplicateChecker()

    def load(self, wallets):

        valid_wallets = []

        for wallet in wallets:

            if self.validator.validate(wallet):
                valid_wallets.append(wallet)

        return self.duplicate.clean(valid_wallets)
