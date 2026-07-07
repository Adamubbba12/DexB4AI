class DuplicateChecker:

    def clean(self, wallets):

        seen = set()

        unique = []

        for wallet in wallets:

            address = wallet["address"]

            if address not in seen:

                seen.add(address)

                unique.append(wallet)

        return unique
