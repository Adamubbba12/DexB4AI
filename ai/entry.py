class EntryPhase:

    def detect(self, age_minutes):

        if age_minutes <= 2:
            return "🟢 GENESIS"

        elif age_minutes <= 10:
            return "🟢 EARLY"

        elif age_minutes <= 60:
            return "🟡 EXPANSION"

        elif age_minutes <= 240:
            return "🟠 TRENDING"

        return "🔴 LATE"
