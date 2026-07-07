import csv


class CSVImporter:

    def load(self, filename):

        wallets = []

        with open(filename, "r", encoding="utf-8") as file:

            reader = csv.DictReader(file)

            for row in reader:

                wallets.append(
                    {
                        "name": row["name"],
                        "address": row["address"],
                        "category": row["category"]
                    }
                )

        return wallets
