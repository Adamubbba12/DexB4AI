






















from ai.score import AIScore
from ai.action import AIAction
from ai.timing import TimingScore


class MasterAI:

    def __init__(self):

        self.score = AIScore()
        self.action = AIAction()
        self.timing = TimingScore()

    def analyze(
        self,
        wallet_confidence,
        risk_score,
        probability,
        liquidity_score,
        age_minutes,
    ):

        timing_score = self.timing.calculate(age_minutes)

        final_score = self.score.calculate(
            wallet_confidence,
            risk_score,
            probability,
            liquidity_score,
            timing_score,
        )

        decision = self.action.decide(final_score)

        return {
            "score": final_score,
            "timing": timing_score,
            "decision": decision,
        }
