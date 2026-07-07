from helius.client import HeliusClient


class LiveListener:

    def __init__(self):

        self.client = HeliusClient()

    def listen(self):

        print()

        print("🎧 Helius Live Listener Started...")

        return True
