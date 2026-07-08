class AIAction:

    def decide(self, score):

        if score >= 90:
            return "🟢 BUY"

        if score >= 70:
            return "🟡 WATCH"

        return "🔴 SKIP"
