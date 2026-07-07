from data.dexscreener import DexScreener
from data.birdeye import BirdEye


class DataSource:

    def __init__(self):
        self.dex = DexScreener()
        self.birdeye = BirdEye()

    def get_data(self):
        print("Loading DexScreener...")
        return self.dex.get_pairs()
