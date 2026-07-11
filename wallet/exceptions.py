"""
wallet/exceptions.py
"""

class DexB4AIError(Exception):
    pass


class APIError(DexB4AIError):
    pass


class ParserError(DexB4AIError):
    pass


class WalletError(DexB4AIError):
    pass


class AlertError(DexB4AIError):
    pass
