class TransactionParser:

    def parse(self, tx):

        return {

            "wallet": tx.get("wallet"),

            "token": tx.get("token"),

            "action": tx.get("action"),

            "amount": tx.get("amount"),

            "timestamp": tx.get("timestamp")

        }
