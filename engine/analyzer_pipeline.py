"""
engine/analyzer_pipeline.py
DexB4AI Analyzer Pipeline
"""

from analyzer.analyzer import TokenAnalyzer


class AnalyzerPipeline:

    def __init__(self):
        self.analyzer = TokenAnalyzer()

    def run(self, wallet_alerts):

        results = []

        for alert in wallet_alerts:

            mint = alert.get("mint")

            if not mint:
                continue

            token = self.analyzer.analyze(mint)

            results.append(
                {
                    "alert": alert,
                    "token": token,
                }
            )

        return results


if __name__ == "__main__":

    sample = [
        {
            "mint": "FScMw4WtHdgAt71hj3RRc9ZK1WGDymLMr72HTUifMRkp",
            "buyer_count": 2,
        }
    ]

    pipeline = AnalyzerPipeline()

    result = pipeline.run(sample)

    from pprint import pprint
    pprint(result)
