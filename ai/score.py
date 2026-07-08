class AIScore:

    def calculate(
        self,
        wallet_confidence,
        risk_score,
        probability,
        liquidity_score,
        timing_score,
    ):

        score = (
            wallet_confidence * 0.30
            + risk_score * 0.20
            + probability * 0.20
            + liquidity_score * 0.15
            + timing_score * 0.15
        )

        return round(score)
