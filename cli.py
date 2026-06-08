import argparse
from bot.validators import (
    validate_symbol,
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price
)
from bot.orders import place_market_order, place_limit_order, print_order_result
from bot.logging_config import setup_logger

logger = setup_logger()


def main():
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")

    parser.add_argument("--symbol", required=True, help="Trading pair e.g. BTCUSDT")
    parser.add_argument("--side", required=True, help="BUY or SELL")
    parser.add_argument("--type", required=True, dest="order_type", help="MARKET or LIMIT")
    parser.add_argument("--quantity", required=True, help="Order quantity e.g. 0.01")
    parser.add_argument("--price", required=False, help="Price (required for LIMIT orders)")

    args = parser.parse_args()

    try:
        # Validate all inputs
        symbol = validate_symbol(args.symbol)
        side = validate_side(args.side)
        order_type = validate_order_type(args.order_type)
        quantity = validate_quantity(args.quantity)

        # Print order summary
        print("\n--- Order Request Summary ---")
        print(f"   Symbol     : {symbol}")
        print(f"   Side       : {side}")
        print(f"   Type       : {order_type}")
        print(f"   Quantity   : {quantity}")

        if order_type == "LIMIT":
            if not args.price:
                raise ValueError("Price is required for LIMIT orders. Use --price")
            price = validate_price(args.price)
            print(f"   Price      : {price}")
            print("-----------------------------\n")
            response = place_limit_order(symbol, side, quantity, price)

        else:
            print("-----------------------------\n")
            response = place_market_order(symbol, side, quantity)

        print_order_result(response)

    except ValueError as e:
        print(f"\n❌ Validation Error: {e}")
        logger.error(f"Validation error: {e}")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        logger.error(f"Unexpected error: {e}")


if __name__ == "__main__":
    main()