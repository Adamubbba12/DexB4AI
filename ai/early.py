class EarlyEntry:

    def alert(self, result):

        if result["action"] == "BUY":

            print()

            print("🚨 EARLY ENTRY ALERT")

            print("======================")

            print("Action :", result["action"])

            print("Tier   :", result["tier"])

            print("Score  :", result["score"])
