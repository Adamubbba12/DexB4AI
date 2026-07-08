class TimingScore:

    def calculate(self, age_minutes):

        if age_minutes <= 2:
            return 100

        if age_minutes <= 5:
            return 90

        if age_minutes <= 10:
            return 70

        return 40
