"""
engine/token_pipeline.py
DexB4AI Token Pipeline
"""

from engine.analyzer_engine import AnalyzerEngine
from engine.security_engine import SecurityEngine


class TokenPipeline:

    def __init__(self):
        self.analyzer = AnalyzerEngine()
        self.security = SecurityEngine()

    def process(self, mint):

        token = self.analyzer.analyze(mint)

        security = self.security.evaluate_token(token)

        token.security_score = security.security_score

        return {
            "token": token,
            "security": security,
        }


if __name__ == "__main__":

    mint = input("Mint Address: ").strip()

    result = TokenPipeline().process(mint)

    print(result["token"])
    print(result["security"])
