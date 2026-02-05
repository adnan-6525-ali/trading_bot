import argparse
from bot.client import get_client
from bot.orders import place_order
from bot.validators import *
from bot.logging_config import setup_logger


def main():
    setup_logger()

    parser = argparse.ArgumentParser()
    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--qty", type=float, required=True)
    parser.add_argument("--price", type=float)

    args = parser.parse_args()

    try:
        validate_side(args.side)
        validate_type(args.type)
        validate_limit_price(args.type, args.price)

        client = get_client()

        print("\nOrder Summary")
        print(vars(args))

        res = place_order(
            client,
            args.symbol,
            args.side,
            args.type,
            args.qty,
            args.price
        )

        print("\nOrder Success")
        print(f"Order ID: {res.get('orderId')}")
        print(f"Status: {res.get('status')}")
        print(f"Executed Qty: {res.get('executedQty')}")
        print(f"Avg Price: {res.get('avgPrice')}")

    except Exception as e:
        print(f"\nOrder Failed: {e}")


if __name__ == "__main__":
    main()
