"""
engine/score_engine.py
DexB4AI Wallet Score Engine
"""


class ScoreEngine:

    def score_wallet(self, stats):

        score = 0

        roi = float(stats.get("roi", 0))
        win_rate = float(stats.get("win_rate", 0))
        rug_rate = float(stats.get("rug_rate", 100))
        market_cap = float(stats.get("avg_entry_mc", 0))
        hold = float(stats.get("avg_hold_minutes", 0))

        score += min(roi / 10, 30)
        score += min(win_rate * 0.4, 40)
        score += max(0, 20 - rug_rate * 2)

        if market_cap <= 500000:
            score += 5

        if 5 <= hold <= 180:
            score += 5

        return round(min(score, 100), 2)

    def score_wallets(self, wallets):
        return 0


if __name__ == "__main__":

    engine = ScoreEngine()

    sample = {
        "roi": 250,
        "win_rate": 82,
        "rug_rate": 1,
        "avg_entry_mc": 15000,
        "avg_hold_minutes": 35,
    }

    print(engine.score_wallet(sample))
