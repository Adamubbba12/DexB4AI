class CoinQueue:

    def __init__(self):

        self.queue = set()

    def add(self, contract):

        if not contract:
            return

        self.queue.add(contract)

    def add_many(self, contracts):

        for contract in contracts:
            self.add(contract)

    def get_all(self):

        return list(self.queue)

    def clear(self):

        self.queue.clear()

    def size(self):

        return len(self.queue)

    def empty(self):

        return len(self.queue) == 0
