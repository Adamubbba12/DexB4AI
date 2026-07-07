class WalletCluster:

    def analyze(self, events):

        result = {
            "elite": 0,
            "whales": 0,
            "smart_money": 0,
            "kols": 0,
            "developers": 0
        }

        for event in events:

            category = event["category"]

            if category in result:

                result[category] += 1

        return result
