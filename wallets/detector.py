class WalletDetector:

    def detect(self, wallet, registry):

        for category in registry:

            for item in registry[category]:

                if item.address == wallet:

                    return {
                        "found": True,
                        "category": category,
                        "wallet": item
                    }

        return {
            "found": False
        }
