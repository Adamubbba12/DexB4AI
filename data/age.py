import time


class TokenAge:

    def calculate(self, created_at):

        if not created_at:

            return "Unknown"

        seconds = int(time.time() - created_at)

        if seconds < 60:

            return f"{seconds} Seconds"

        minutes = seconds // 60

        if minutes < 60:

            return f"{minutes} Minutes"

        hours = minutes // 60

        return f"{hours} Hours"
