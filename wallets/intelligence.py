from wallets.cluster import WalletCluster
from wallets.weight import WalletWeight
from wallets.confidence import WalletConfidence


class WalletIntelligence:

    def __init__(self):

        self.cluster = WalletCluster()
        self.weight = WalletWeight()
        self.confidence = WalletConfidence()

    def analyze(self, events):

        cluster = self.cluster.analyze(events)

        weight = self.weight.calculate(cluster)

        confidence = self.confidence.calculate(
            cluster["elite"],
            cluster["whales"],
            cluster["smart_money"],
            cluster["kols"],
            cluster["developers"]
        )

        return {

            "cluster": cluster,

            "weight": weight,

            "confidence": confidence

        }
