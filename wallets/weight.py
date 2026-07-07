class WalletWeight:

    WEIGHTS = {

        "elite": 10,

        "whales": 8,

        "smart_money": 9,

        "kols": 7,

        "developers": 6

    }

    def calculate(self, cluster):

        score = 0

        for category, count in cluster.items():

            score += self.WEIGHTS.get(category, 0) * count

        return score
