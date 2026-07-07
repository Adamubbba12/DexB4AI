from data.datasource import DataSource
from data.merge import Merge
from engine.normalizer import Normalizer
from engine.filter import FilterEngine
from config.settings import MAX_RESULTS


class Scanner:

    def __init__(self):

        self.datasource = DataSource()
        self.normalizer = Normalizer()
        self.merge = Merge()
        self.filter = FilterEngine()

    def scan(self):

        print("===================================")
        print("      Welcome to DexB4AI")
        print(" Solana AI Coin Scanner Starting...")
        print("===================================")

        print("[1/5] Loading Data Sources...")

        if not self.datasource.birdeye.test_connection():
            print("BirdEye unavailable. Continuing with DexScreener only...")

        data = self.datasource.get_data()

        if data is None:
            print("Connection Failed.")
            return

        print("[2/5] Data Sources Ready!")

        pairs = data["pairs"]

        print(f"Pairs Loaded: {len(pairs)}")
        print()

        results = []

        for pair in pairs:

            # Normalize DexScreener data
            dex_coin = self.normalizer.normalize(pair)

            # Get extra data from BirdEye using Contract Address
            bird_coin = self.datasource.birdeye.get_token(
                dex_coin["contract"]
            )

            # Merge DexScreener + BirdEye
            coin = self.merge.merge(
                dex_coin,
                bird_coin
            )

            # Filter quality coins
            if not self.filter.is_valid(coin):
                continue

            # Build Coin Object
            results.append(
                self.filter.build_coin(coin)
            )

            if len(results) >= MAX_RESULTS:
                break

        if not results:
            print("No quality coins found.")
            return

        print()
        print(f"Top {len(results)} Quality Coins")
        print("--------------------------------")

        for coin in results:
            coin.info()
