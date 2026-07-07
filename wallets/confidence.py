class WalletConfidence:

    def calculate(
        self,
        elite,
        whales,
        smart,
        kols,
        developers
    ):

        score = (
            elite * 10 +
            whales * 8 +
            smart * 9 +
            kols * 7 +
            developers * 6
        )

        if score > 100:
            score = 100

        return score
