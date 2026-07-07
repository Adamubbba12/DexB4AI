class SignalQuality:

    def stars(self, score):

        if score >= 96:
            return "★★★★★"

        if score >= 90:
            return "★★★★☆"

        if score >= 80:
            return "★★★☆☆"

        if score >= 70:
            return "★★☆☆☆"

        return "★☆☆☆☆"
