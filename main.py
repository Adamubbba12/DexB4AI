"""
DexB4AI Main Entry
"""

from engine.sniper_engine import SniperEngine


def main():
    print("=" * 60)
    print("DexB4AI v1.0 Starting...")
    print("=" * 60)

    engine = SniperEngine()
    alerts = engine.run()

    print("=" * 60)
    print(f"Completed. Total Alerts: {len(alerts)}")
    print("=" * 60)


if __name__ == "__main__":
    main()
