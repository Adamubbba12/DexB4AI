"""
engine/alert_engine.py
DexB4AI Alert Engine
"""

from datetime import datetime

from config.settings import PREPUMP_ALERT_SCORE
from utils.logger import get_logger

logger = get_logger()


class AlertEngine:

    def __init__(self, min_score=PREPUMP_ALERT_SCORE):
        self.min_score = min_score

    def build_alert(self, token, prepump_result):

        score = prepump_result.get("prepump_score", 0)

        return {
            "token": token,
            "score": score,
            "alert": score >= self.min_score,
            "time": datetime.utcnow().isoformat(),
            "reasons": prepump_result.get("reasons", []),
        }

    def should_alert(self, prepump_result):
        return prepump_result.get(
            "prepump_score",
            0,
        ) >= self.min_score

    def process(self, token, prepump_result):

        alert = self.build_alert(token, prepump_result)

        if alert["alert"]:

            logger.info("=" * 60)
            logger.info("DEXB4AI ALERT")
            logger.info(f"Token : {alert['token']}")
            logger.info(f"Score : {alert['score']}")

            for reason in alert["reasons"]:
                logger.info(f"Reason : {reason}")

            logger.info(f"Time : {alert['time']}")
            logger.info("=" * 60)

        return alert


if __name__ == "__main__":

    sample = {
        "prepump_score": 89.2,
        "reasons": [
            "high_wallet_score",
            "wallet_cluster",
            "high_security",
        ],
    }

    engine = AlertEngine()

    print(engine.process("TEST_TOKEN", sample))
