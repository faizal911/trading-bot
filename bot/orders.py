from bot.client import post_order
from bot.logging_config import setup_logger

logger = setup_logger()


def place_market_order(symbol: str, side: str, quantity: float) -> dict:
    params = {
        "symbol": symbol,
        "side": side,
        "type": "MARKET",
        "quantity": quantity
    }

    logger.info(f"Placing MARKET order | {side} {quantity} {symbol}")
    return post_order(params)


def place_limit_order(symbol: str, side: str, quantity: float, price: float) -> dict:
    params = {
        "symbol": symbol,
        "side": side,
        "type": "LIMIT",
        "quantity": quantity,
        "price": price,
        "timeInForce": "GTC"
    }

    logger.info(f"Placing LIMIT order | {side} {quantity} {symbol} @ {price}")
    return post_order(params)


def print_order_result(response: dict):
    print("\n--- Order Result ---")

    if "code" in response:
        print(f"❌ Error {response['code']}: {response['msg']}")
        logger.error(f"Order failed: {response}")
        return

    print(f"✅ Order placed successfully!")
    print(f"   Order ID   : {response.get('orderId')}")
    print(f"   Symbol     : {response.get('symbol')}")
    print(f"   Side       : {response.get('side')}")
    print(f"   Type       : {response.get('type')}")
    print(f"   Status     : {response.get('status')}")
    print(f"   Quantity   : {response.get('origQty')}")
    print(f"   Executed   : {response.get('executedQty')}")
    print(f"   Avg Price  : {response.get('avgPrice')}")
    print("--------------------\n")

    logger.info(f"Order success | ID: {response.get('orderId')} | Status: {response.get('status')}")