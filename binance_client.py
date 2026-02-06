from binance.client import Client
import logging




class BinanceClient:
    def __init__(self,api_key,api_secret):
        self.client = Client(api_key,api_secret,testnet=True)
        self.client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

    def place_order(self,symbol,side,order_type,qty,price=None):
        try:
            logging.info("Sending Order Request")

            params =  {
                "symbol": symbol,
                "side": side,
                "type": order_type,
                "quantity": qty
            }
            if order_type == "LIMIT":
                params["price"] = price
                params["timeInForce"] = "GTC"

            response =self.client.futures_create_order(**params)

            logging.info(f"Response: {response}")
            return response

        except Exception as e:
            logging.error(f"API Error: {e}")
            raise

    def get_order(self, symbol, order_id):
        try:
            logging.info(f"Fetching order {order_id}")

            response = self.client.futures_get_order(
                symbol=symbol,
                orderId=order_id
            )

            logging.info(f"Order Status Response: {response}")
            return response

        except Exception as e:
            logging.error(f"Get Order Error: {e}")
            raise


