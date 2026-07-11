import json
import os


class ProfileManager:

    def __init__(self):

        self.file = "wallet/profiles.json"

        if not os.path.exists(self.file):

            with open(self.file, "w") as f:

                json.dump([], f, indent=4)

    def load(self):

        with open(self.file, "r") as f:

            return json.load(f)

    def save(self, profiles):

        with open(self.file, "w") as f:

            json.dump(profiles, f, indent=4)

    def get(self, wallet):

        for profile in self.load():

            if profile["wallet"] == wallet:
                return profile

        return None

    def add(self, wallet):

        profiles = self.load()

        for profile in profiles:

            if profile["wallet"] == wallet:
                return

        profiles.append({

            "wallet": wallet,

            "score": 50,

            "confidence": "LOW",

            "roi": 0,

            "win_rate": 0,

            "total_trades": 0,

            "successful_trades": 0,

            "rug_count": 0,

            "average_entry_mc": 0,

            "average_hold_minutes": 0,

            "last_seen": "",

            "status": "ACTIVE"

        })

        self.save(profiles)

    def update(self, wallet, data):

        profiles = self.load()

        for profile in profiles:

            if profile["wallet"] == wallet:

                profile.update(data)

                break

        self.save(profiles)

    def remove(self, wallet):

        profiles = self.load()

        profiles = [

            p for p in profiles

            if p["wallet"] != wallet

        ]

        self.save(profiles)

    def all(self):

        return self.load()

    def count(self):

        return len(self.load())

    def top(self, limit=30):

        profiles = sorted(

            self.load(),

            key=lambda x: x["score"],

            reverse=True

        )

        return profiles[:limit]
