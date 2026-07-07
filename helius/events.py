from wallets.event import WalletEvent


class EventBuilder:

    def build(self, data):

        return WalletEvent(

            wallet=data["wallet"],

            token=data["token"],

            action=data["action"],

            amount=data["amount"],

            timestamp=data["timestamp"]

        )
