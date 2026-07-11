"""
analyzer/analyzer.py
DexB4AI Token Analyzer
"""

from pprint import pprint

from services.helius import HeliusClient
from services.dexscreener import DexScreenerClient
from utils.number_formatter import format_number


class TokenAnalyzer:

    def __init__(self):
        self.helius = HeliusClient()
        self.dex = DexScreenerClient()

    def analyze(self, mint):

        result = {
            "mint": mint,
            "status": "UNKNOWN",
        }

        # -----------------------------
        # Helius Metadata
        # -----------------------------
        try:
            metadata = self.helius.get_token_metadata(mint)

            if isinstance(metadata, list) and metadata:
                info = metadata[0]

                result["name"] = info.get("name", "Unknown")
                result["symbol"] = info.get("symbol", "Unknown")
                result["decimals"] = info.get("decimals", 0)
                result["supply"] = info.get("supply", 0)

        except Exception as e:
            result["helius_error"] = str(e)

        # -----------------------------
        # DexScreener
        # -----------------------------
        try:

            market = self.dex.get_token(mint)

            print("\nDEBUG MARKET:")
            pprint(market)

            mc = market.get("market_cap") or 0
            fdv = market.get("fdv") or 0
            liq = market.get("liquidity_usd") or 0
            vol = market.get("volume_24h") or 0

            result["dex"] = market.get("dex")
            result["chain"] = market.get("chain")
            result["pair"] = market.get("pair")
            result["price_usd"] = market.get("price_usd")

            result["market_cap"] = mc
            result["market_cap_text"] = format_number(mc)

            result["fdv"] = fdv
            result["fdv_text"] = format_number(fdv)

            result["liquidity_usd"] = liq
            result["liquidity_text"] = format_number(liq)

            result["volume_24h"] = vol
            result["volume_text"] = format_number(vol)

        except Exception as e:
            result["dex_error"] = str(e)

        result["status"] = "OK"

        return result


if __name__ == "__main__":

    analyzer = TokenAnalyzer()

    mint = input("Mint Address: ").strip()

    data = analyzer.analyze(mint)

    print("\nRAW RESULT:")
    pprint(data)

    print("\n" + "=" * 50)
    print("TOKEN ANALYSIS")
    print("=" * 50)
    print("Mint       :", data.get("mint"))
    print("DEX        :", data.get("dex"))
    print("Price      :", data.get("price_usd"))
    print("Market Cap :", data.get("market_cap_text"))
    print("Liquidity  :", data.get("liquidity_text"))
    print("Volume24h  :", data.get("volume_text"))
    print("FDV        :", data.get("fdv_text"))
    print("=" * 50)
