from logger import setup_logger
from binance_client import BinanceClient
import typer
import time
import os

API_KEY = os.getenv("BINANCE_KEY")
API_SECRET = os.getenv("BINANCE_SECRET")



app = typer.Typer()

@app.command()
def order(symbol:str,
          side:str,
          order_type:str,
          quantity:float,
          price:float=None,
          stop_price:float=None):

    setup_logger()

    side = side.upper()
    order_type = order_type.upper()

    if side not in ["BUY", "SELL"]:
        print("Invalid Side")
        return
    if order_type=="LIMIT" and price is None:
        print("Price required in LIMIT")
        return
    if order_type == "STOP_LIMIT" and (price is None or stop_price is None):
        print("STOP_LIMIT requires --price and --stop-price")
        return

    binance_client = BinanceClient(API_KEY,API_SECRET)

    print("Order Summary: ")
    print(symbol, side, order_type, quantity, price)

    try:
        res = binance_client.place_order(symbol, side, order_type, quantity, price,stop_price)

        if not res or "orderId" not in res:
            print("FAILED – Order not created")
            return



        print("Order Response:")
        print("Order ID: ", res.get("orderId"))
        print("Status:", res.get("status"))
        print("Executed Qty:", res.get("executedQty"))
        print("Avg Price:", res.get("avgPrice"))
        # print(res)
        print("\nSUCCESS")



        time.sleep(5)

        updated = binance_client.get_order(symbol, res.get("orderId"))

        print("\nUpdated Order Status:")
        print("Status:", updated.get("status"))
        print("Executed Qty:", updated.get("executedQty"))
        print("Avg Price:", updated.get("avgPrice"))

    except Exception as e:
        print("\nFAILED:",e)

if __name__ == "__main__":
    app()



