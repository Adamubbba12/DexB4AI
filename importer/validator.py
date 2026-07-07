class WalletValidator:

    REQUIRED_FIELDS = [
        "name",
        "address",
        "category"
    ]

    VALID_CATEGORIES = [
        "elite",
        "whales",
        "smart_money",
        "kols",
        "developers"
    ]

    def validate(self, wallet):

        for field in self.REQUIRED_FIELDS:
            if field not in wallet:
                return False

        if wallet["category"] not in self.VALID_CATEGORIES:
            return False

        if len(wallet["address"]) < 32:
            return False

        return True
