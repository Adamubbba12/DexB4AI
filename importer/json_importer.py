import json


class JSONImporter:

    def load(self, filename):

        with open(filename, "r", encoding="utf-8") as file:

            return json.load(file)
