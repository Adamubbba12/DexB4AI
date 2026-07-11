"""
engine/sniper_engine_v2.py
DexB4AI Sniper Engine V2
"""

from engine.wallet_pipeline import WalletPipeline
from engine.analyzer_pipeline import AnalyzerPipeline
from engine.security_pipeline import SecurityPipeline
from engine.score_pipeline import ScorePipeline
from engine.prepump_pipeline import PrePumpPipeline
from engine.alert_pipeline import AlertPipeline


class SniperEngineV2:

    def __init__(self):

        self.wallet = WalletPipeline()
        self.analyzer = AnalyzerPipeline()
        self.security = SecurityPipeline()
        self.score = ScorePipeline()
        self.prepump = PrePumpPipeline()
        self.alert = AlertPipeline()

    def run(self):

        print("=" * 60)
        print("DexB4AI Sniper Engine V2")
        print("=" * 60)

        # Stage 1
        wallet_alerts = self.wallet.run()

        print(f"Wallet Alerts : {len(wallet_alerts)}")

        if not wallet_alerts:
            print("No wallet alerts detected.")
            return []

        # Stage 2
        analyzed = self.analyzer.run(wallet_alerts)

        # Stage 3
        secured = self.security.run(analyzed)

        # Stage 4
        scored = self.score.run(secured)

        # Stage 5
        prepump = self.prepump.run(scored)

        # Stage 6
        alerts = self.alert.run(prepump)

        print()
        print("=" * 60)
        print(f"Pipeline Finished : {len(alerts)} alerts")
        print("=" * 60)

        return alerts


if __name__ == "__main__":

    engine = SniperEngineV2()

    result = engine.run()

    print()
    print("Final Results")
    print("=" * 60)

    from pprint import pprint

    pprint(result)
