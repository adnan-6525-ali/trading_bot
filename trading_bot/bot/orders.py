import logging

def place_order(client, symbol, side, order_type, qty, price=None):
    try:
        logging.info(f"Sending order: {symbol} {side} {order_type} {qty} {price}")

        params = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": qty
        }

        if order_type == "LIMIT":
            params["price"] = price
            params["timeInForce"] = "GTC"

        response = client.futures_create_order(**params)

        logging.info(f"Response: {response}")
        return response

    except Exception as e:
        logging.error(f"Order failed: {str(e)}")
        raise
