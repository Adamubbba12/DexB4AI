class Wallet:

    def __init__(
        self,
        name,
        address,
        category,
        network="solana",
        status="active"
    ):

        self.name = name
        self.address = address
        self.category = category
        self.network = network
        self.status = status

    def to_dict(self):

        return {
            "name": self.name,
            "address": self.address,
            "category": self.category,
            "network": self.network,
            "status": self.status
        }
