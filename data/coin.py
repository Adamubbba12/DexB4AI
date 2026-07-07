from utils.formatter import format_number


class Coin:

    def __init__(
        self,
        name,
        symbol,
        chain,
        price,
        liquidity,
        volume,
        fdv,
        contract,
        dex,
        age,
        sources,
        marketcap=0,
        website="N/A",
        twitter="N/A",
        telegram="N/A"
    ):

        self.name = name
        self.symbol = symbol
        self.chain = chain
        self.price = price
        self.liquidity = liquidity
        self.volume = volume
        self.fdv = fdv
        self.marketcap = marketcap
        self.contract = contract
        self.dex = dex
        self.age = age
        self.website = website
        self.twitter = twitter
        self.telegram = telegram
        self.sources = sources

    def info(self):

        print("════════════════════════════════════")
        print(f"🪙 {self.name} ({self.symbol})")
        print("════════════════════════════════════")

        print(f"📄 CA         : {self.contract}")
        print(f"⏳ Age        : {self.age}")
        print(f"🏪 DEX        : {self.dex}")

        print("------------------------------------")

        print(f"💰 Price      : ${self.price}")
        print(f"🏦 Market Cap : {format_number(self.marketcap)}")
        print(f"💧 Liquidity  : {format_number(self.liquidity)}")
        print(f"📊 Volume     : {format_number(self.volume)}")
        print(f"📈 FDV        : {format_number(self.fdv)}")

        print("------------------------------------")

        print(f"🌐 Website    : {self.website}")
        print(f"🐦 Twitter    : {self.twitter}")
        print(f"💬 Telegram   : {self.telegram}")

        print("------------------------------------")

        print("📡 VERIFIED SOURCES")

        for source in self.sources:
            print(f"✅ {source}")

        print("════════════════════════════════════")
