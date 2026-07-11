"""
wallet/parser.py
DexB4AI Transaction Parser
"""


class WalletParser:

    def _format_amount(self, amount):

        if amount >= 1_000_000_000:
            return f"{amount / 1_000_000_000:.2f}B"

        if amount >= 1_000_000:
            return f"{amount / 1_000_000:.2f}M"

        if amount >= 1_000:
            return f"{amount / 1_000:.2f}K"

        return f"{amount:.2f}"

    def parse_transactions(self, transactions):

        parsed = []

        for tx in transactions:

            try:

                signature = tx.get("signature")
                timestamp = tx.get("timestamp")

                swap = tx.get("events", {}).get("swap")

                if not swap:
                    continue

                outputs = swap.get("tokenOutputs", [])

                if not outputs:
                    continue

                token = outputs[0]

                raw = token.get(
                    "rawTokenAmount",
                    {}
                )

                decimals = raw.get("decimals", 0)

                raw_amount = int(
                    raw.get("tokenAmount", 0)
                )

                amount = raw_amount / (10 ** decimals)

                parsed.append(
                    {
                        "signature": signature,
                        "timestamp": timestamp,
                        "type": "BUY",
                        "mint": token.get("mint"),
                        "amount_raw": raw_amount,
                        "amount": amount,
                        "amount_ui": self._format_amount(amount),
                        "decimals": decimals,
                    }
                )

            except Exception:
                continue

        return parsed


if __name__ == "__main__":

    print("Wallet Parser Ready")
