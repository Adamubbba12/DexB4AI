"""
wallet/validator.py
"""

import re


class WalletValidator:

    @staticmethod
    def is_wallet(address):

        if not isinstance(address, str):
            return False

        return bool(
            re.fullmatch(
                r"[1-9A-HJ-NP-Za-km-z]{32,44}",
                address,
            )
        )

    @staticmethod
    def is_signature(signature):

        if not isinstance(signature, str):
            return False

        return len(signature) >= 64
