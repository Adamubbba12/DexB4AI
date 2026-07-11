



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
        age_minutes
    ):

        timing = self.timing.calculate(age_minutes)

        score = self.score.calculate(
            wallet_confidence,
            risk_score,
            probability,
            liquidity_score,
            timing
        )

        action = self.action.decide(score)

        return {
            "score": score,
            "timing": timing,
            "action": action
        }
