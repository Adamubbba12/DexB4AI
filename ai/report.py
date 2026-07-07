class AIReport:

    def show(self, result):

        print()

        print("════════════════════════════")

        print("🧠 AI ANALYSIS")

        print("════════════════════════════")

        print(f"Tier        : {result['tier']}")

        print(f"AI Score    : {result['score']}/100")

        print(f"Signal      : {result['signal']}")

        print(f"Entry Phase : {result['entry']}")

        print(f"Action      : {result['action']}")

        print()

        print("Probability")

        print("----------------------------")

        print(f"2× : {result['probability']['2x']}%")

        print(f"5× : {result['probability']['5x']}%")

        print(f"10×: {result['probability']['10x']}%")
