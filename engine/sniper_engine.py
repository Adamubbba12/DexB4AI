"""
engine/sniper_engine.py
DexB4AI Sniper Engine
"""

from engine.wallet_engine import WalletEngine
from engine.score_engine import ScoreEngine
from engine.prepump_engine import PrePumpEngine
from engine.alert_engine import AlertEngine


class SniperEngine:

    def __init__(self):
        self.wallet_engine = WalletEngine()
        self.score_engine = ScoreEngine()
        self.prepump_engine = PrePumpEngine()
        self.alert_engine = AlertEngine()

    def run(self):

        print("=" * 60)
        print("DexB4AI Sniper Engine Started")
        print("=" * 60)

        wallet_alerts = self.wallet_engine.run()

        if not wallet_alerts:
            print("No wallet activity detected.")
            return []

        alerts = []

        for item in wallet_alerts:

            buyers = item.get("buyers", [])
            buyer_count = item.get("buyer_count", 0)

            wallet_score = self.score_engine.score_wallets(
                buyers
            )

            prepump = self.prepump_engine.evaluate(
                buyer_count=buyer_count,
                wallet_score=wallet_score,
                liquidity_ok=True,
                contract_safe=True,
            )

            alert = self.alert_engine.process(
                item.get("mint", "UNKNOWN"),
                prepump,
            )

            alerts.append(alert)

        print()
        print(f"Finished. Alerts Generated: {len(alerts)}")

        return alerts


if __name__ == "__main__":
    SniperEngine().run()
