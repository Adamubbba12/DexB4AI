class Metadata:

    def __init__(self, token):

        self.token = token

    def parse(self):

        return {

            "website": self.token.get("website", "N/A"),

            "twitter": self.token.get("twitter", "N/A"),

            "telegram": self.token.get("telegram", "N/A")

        }
