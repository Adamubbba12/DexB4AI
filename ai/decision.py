class AIDecision:

    def decide(
        self,
        confidence,
        weight,
        liquidity,
        risk
    ):

        score = confidence

        if weight >= 50:
            score += 5

        if liquidity >= 50000:
            score += 5

        if risk == "SAFE":
            score += 5

        if score > 100:
            score = 100

        if score >= 96:
            tier = "S-TIER"
            action = "BUY"

        elif score >= 90:
            tier = "A-TIER"
            action = "BUY"

        elif score >= 80:
            tier = "B-TIER"
            action = "WATCH"

        elif score >= 70:
            tier = "C-TIER"
            action = "WATCH"

        else:
            tier = "D-TIER"
            action = "IGNORE"

        return {
            "score": score,
            "tier": tier,
            "action": action
        }
