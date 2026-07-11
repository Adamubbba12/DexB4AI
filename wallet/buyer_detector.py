"""
wallet/buyer_detector.py
DexB4AI Buyer Detector
"""

from collections import defaultdict


class BuyerDetector:

    def __init__(self, threshold=2):
        self.threshold = threshold

    def detect(self, events):

        grouped = defaultdict(list)

        for event in events:

            if event.get("type") != "BUY":
                continue

            mint = event.get("mint")
            wallet = event.get("wallet")

            if not mint or not wallet:
                continue

            grouped[mint].append(event)

        alerts = []

        for mint, buys in grouped.items():

            unique_wallets = sorted(
                {
                    buy["wallet"]
                    for buy in buys
                }
            )

            if len(unique_wallets) < self.threshold:
                continue

            total_amount = sum(
                float(buy.get("amount", 0))
                for buy in buys
            )

            alerts.append(
                {
                    "mint": mint,
                    "buyers": unique_wallets,
                    "buyer_count": len(unique_wallets),
                    "count": len(unique_wallets),
                    "buy_count": len(buys),
                    "total_amount": round(total_amount, 2),
                }
            )

        alerts.sort(
            key=lambda x: x["buyer_count"],
            reverse=True,
        )

        return alerts


if __name__ == "__main__":

    detector = BuyerDetector()

    sample = [
        {
            "wallet": "A",
            "mint": "TOKEN1",
            "type": "BUY",
            "amount": 12000,
        },
        {
            "wallet": "B",
            "mint": "TOKEN1",
            "type": "BUY",
            "amount": 8500,
        },
    ]

    print(detector.detect(sample))
