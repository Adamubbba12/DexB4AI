"""
engine/alert_pipeline.py
DexB4AI Alert Pipeline
"""

from engine.alert_engine import AlertEngine


class AlertPipeline:

    def __init__(self):
        self.engine = AlertEngine()

    def run(self, prepump_results):

        alerts = []

        for item in prepump_results:

            token = item.get("token", {})
            prepump = item.get("prepump", {})

            alert = self.engine.process(
                token.get("mint", "UNKNOWN"),
                prepump,
            )

            item["final_alert"] = alert

            alerts.append(item)

        return alerts


if __name__ == "__main__":

    sample = [
        {
            "token": {
                "mint": "TEST_TOKEN",
            },
            "prepump": {
                "score": 82,
                "signal": "BUY",
            },
        }
    ]

    pipeline = AlertPipeline()

    print(pipeline.run(sample))
