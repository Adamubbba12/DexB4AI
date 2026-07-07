class Probability:

    def estimate(self, score):

        return {

            "2x": min(99, score + 5),

            "5x": min(95, score - 5),

            "10x": min(90, score - 20)

        }
