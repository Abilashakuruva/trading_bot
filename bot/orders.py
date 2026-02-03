from binance.enums import *
from .logging_config import setup_logger

logger = setup_logger()

def place_order(client, symbol, side, order_type, quantity, price=None):
    params = {
        "symbol": symbol,
        "side": side,
        "type": order_type,
        "quantity": quantity,
    }

    if order_type == "LIMIT":
        params["price"] = price
        params["timeInForce"] = TIME_IN_FORCE_GTC

    logger.info(f"SENT: {params}")

    try:
        response = client.futures_create_order(**params)
        logger.info(f"RECEIVED: {response}")
        return response
    except Exception as e:
        logger.error(f"ERROR: {str(e)}")
        raise
