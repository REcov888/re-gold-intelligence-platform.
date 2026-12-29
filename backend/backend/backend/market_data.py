
from datetime import datetime, timezone


def get_market_status():
    return {
        "symbol": "XAUUSD",
        "broker_symbol": "XAUUSDstd",
        "market": "Gold",
        "data_source": "Not connected",
        "price": None,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "status": "waiting_for_market_data"
    }
