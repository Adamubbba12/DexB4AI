from data.datasource import DataSource
from data.merge import Merge
from engine.normalizer import Normalizer
from engine.filter import FilterEngine
from engine.engine import MasterEngine
from config.settings import (
    MAX_RESULTS,
    ENABLE_WALLET_TRACKING
)

try:
    from wallet.registry import WalletRegistry
except:
    WalletRegistry = None


class Scanner:

    def __init__(self):

        self.datasource = DataSource()
        self.normalizer = Normalizer()
        self.merge = Merge()
        self.filter = FilterEngine()
        self.master = MasterEngine()

        if ENABLE_WALLET_TRACKING and WalletRegistry:
            self.wallet = WalletRegistry()
        else:
            self.wallet = None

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

        wallet_hits = set()

        if self.wallet:

            print("[3/5] Checking Smart Wallets...")

            try:
                wallet_hits = self.wallet.scan()
                print(f"Wallet Hits: {len(wallet_hits)}")
            except:
                wallet_hits = set()
                print("Wallet Registry Offline. Using Market Scanner.")

        results = []

        for pair in pairs:

            dex_coin = self.normalizer.normalize(pair)

            if wallet_hits:
                if dex_coin["contract"] not in wallet_hits:
                    continue

            bird_coin = self.datasource.birdeye.get_token(
                dex_coin["contract"]
            )

            coin = self.merge.merge(
                dex_coin,
                bird_coin
            )

            if not self.filter.is_valid(coin):
                continue

            coin_obj = self.filter.build_coin(coin)

            results.append(coin_obj)

            if len(results) >= MAX_RESULTS:
                break

        if not results:

            if wallet_hits:
                print("No wallet coins matched filters.")
            else:
                print("No quality coins found.")

            return

        print()
        print(f"Top {len(results)} Quality Coins")
        print("--------------------------------")

        for coin in results:
            coin.info()
            self.master.analyze(coin)
