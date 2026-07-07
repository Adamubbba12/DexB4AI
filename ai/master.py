from ai.decision import AIDecision
from ai.signal import SignalQuality
from ai.entry import EntryPhase
from ai.probability import Probability


class MasterAI:

    def __init__(self):

        self.decision = AIDecision()
        self.signal = SignalQuality()
        self.entry = EntryPhase()
        self.probability = Probability()

    def analyze(
        self,
        confidence,
        weight,
        liquidity,
        risk,
        age_minutes
    ):

        decision = self.decision.decide(
            confidence,
            weight,
            liquidity,
            risk
        )

        return {

            "score": decision["score"],

            "tier": decision["tier"],

            "action": decision["action"],

            "signal": self.signal.stars(
                decision["score"]
            ),

            "entry": self.entry.detect(
                age_minutes
            ),

            "probability": self.probability.estimate(
                decision["score"]
            )

        }
