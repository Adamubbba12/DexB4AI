import time


class TokenAge:

    def calculate(self, created_at):

        if not created_at:
            return "Unknown"

        # DexScreener yana amfani da milliseconds
        if created_at > 1000000000000:
            created_at = created_at / 1000

        seconds = int(time.time() - created_at)

        if seconds < 0:
            seconds = 0

        if seconds < 60:
            return f"{seconds} Seconds"

        minutes = seconds // 60

        if minutes < 60:
            return f"{minutes} Minutes"

        hours = minutes // 60

        if hours < 24:
            return f"{hours} Hours"

        days = hours // 24

        return f"{days} Days"
