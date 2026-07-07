class Socials:

    def extract(self, token):

        return {

            "website": token.get("website", "N/A"),

            "twitter": token.get("twitter", "N/A"),

            "telegram": token.get("telegram", "N/A")

        }
