class MarketCap:

    def calculate(self, token):

        if "marketCap" in token:

            return token["marketCap"]

        return token.get("fdv", 0)
