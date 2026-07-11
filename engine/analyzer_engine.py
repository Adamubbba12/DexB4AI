"""
engine/analyzer_engine.py
DexB4AI Analyzer Engine
"""

from analyzer.analyzer import TokenAnalyzer
from core.models import TokenModel


class AnalyzerEngine:

    def __init__(self):
        self.analyzer = TokenAnalyzer()

    def analyze(self, mint: str):

        data = self.analyzer.analyze(mint)

        if isinstance(data, TokenModel):
            return data

        token = TokenModel(
            mint=data.get("mint", mint),
            name=data.get("name", "Unknown"),
            symbol=data.get("symbol", "Unknown"),
            dex=data.get("dex", ""),
            chain=data.get("chain", ""),
            pair=data.get("pair", ""),
            price_usd=data.get("price_usd", 0),
            market_cap=data.get("market_cap", 0),
            liquidity=data.get("liquidity_usd", 0),
            volume24h=data.get("volume_24h", 0),
            fdv=data.get("fdv", 0),
        )

        return token


if __name__ == "__main__":

    mint = input("Mint Address: ").strip()

    token = AnalyzerEngine().analyze(mint)

    print(token)
