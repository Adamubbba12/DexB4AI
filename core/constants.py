"""
core/constants.py
DexB4AI Global Constants
"""

# Buyer Detection
BUYER_THRESHOLD = 2

# Wallet Score
MIN_WALLET_SCORE = 70

# PrePump Score
MIN_PREPUMP_SCORE = 80

# Security
MIN_SECURITY_SCORE = 80

# Liquidity Filters (USD)
MIN_LIQUIDITY = 1000
MAX_LIQUIDITY = 500000

# Market Cap Filters (USD)
MIN_MARKET_CAP = 1000
MAX_MARKET_CAP = 10000000

# Volume Filters (24H)
MIN_VOLUME_24H = 100

# Scanner
SCAN_INTERVAL = 30  # seconds

# Alert Levels
INFO = "INFO"
WARNING = "WARNING"
HIGH = "HIGH"
CRITICAL = "CRITICAL"
