from wallets.engine import WalletEngine
from ai.master import MasterAI
from ai.report import AIReport


class MasterEngine:

    def __init__(self):

        self.wallets = WalletEngine()
        self.ai = MasterAI()
        self.report = AIReport()

    def analyze(self, coin):

        wallet = self.wallets.analyze()

        result = self.ai.analyze(

            wallet_confidence=wallet["confidence"],

            risk_score=90,

            probability=94,

            liquidity_score=88,

            age_minutes=1

        )

        report = {

            "tier": "A+",

            "score": result["score"],

            "signal": "EARLY ENTRY",

            "entry": "0-2 Minutes",

            "action": result["action"],

            "probability": {

                "2x": 96,

                "5x": 83,

                "10x": 61

            }

        }

        self.report.show(report)
