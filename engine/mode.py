from config.settings import (
    SCAN_MODE,
    SNIPER_MAX_AGE,
    EARLY_MAX_AGE
)


class ScanMode:

    def __init__(self):
        self.mode = SCAN_MODE.upper()

    def current(self):
        return self.mode

    def max_age(self):

        if self.mode == "SNIPER":
            return SNIPER_MAX_AGE

        if self.mode == "EARLY":
            return EARLY_MAX_AGE

        return EARLY_MAX_AGE

    def is_sniper(self):
        return self.mode == "SNIPER"

    def is_early(self):
        return self.mode == "EARLY"

    def description(self):

        if self.mode == "SNIPER":
            return "SNIPER MODE (0-5 Minutes)"

        if self.mode == "EARLY":
            return "EARLY MODE (0-30 Minutes)"

        return "UNKNOWN MODE"
