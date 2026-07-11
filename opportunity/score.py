class OpportunityScore:

    def calculate(
        self,
        wallet_confidence,
        wallet_weight,
        liquidity_score,
        marketcap_score,
        age_score,
        risk_score
    ):

        score = (
            wallet_confidence * 0.25 +
            wallet_weight * 0.20 +
            liquidity_score * 0.15 +
            marketcap_score * 0.15 +
            age_score * 0.15 +
            risk_score * 0.10
        )

        if score > 100:
            score = 100

        return round(score)
