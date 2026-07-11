"""
wallet/utils.py
DexB4AI Utility Functions
"""

from datetime import datetime, timezone


def utc_now():
    return datetime.now(timezone.utc)


def utc_now_iso():
    return utc_now().isoformat()


def safe_float(value, default=0.0):
    try:
        return float(value)
    except (TypeError, ValueError):
        return default


def safe_int(value, default=0):
    try:
        return int(value)
    except (TypeError, ValueError):
        return default


def percentage(part, total):
    if total <= 0:
        return 0.0
    return round((part / total) * 100, 2)


def clamp(value, minimum, maximum):
    return max(minimum, min(value, maximum))


def format_amount(value, decimals=2):
    try:
        return round(float(value), decimals)
    except (TypeError, ValueError):
        return 0.0


def timestamp():
    return int(datetime.now(timezone.utc).timestamp())
