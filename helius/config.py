from config.api import BIRDEYE_API_KEY

# Helius API Key
HELIUS_API_KEY = ""

# Mainnet RPC
HELIUS_RPC = (
    f"https://mainnet.helius-rpc.com/?api-key={HELIUS_API_KEY}"
)

# WebSocket Endpoint
HELIUS_WS = (
    f"wss://mainnet.helius-rpc.com/?api-key={HELIUS_API_KEY}"
)

# Polling interval (seconds)
POLL_INTERVAL = 2
