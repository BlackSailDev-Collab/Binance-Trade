from binance.client import Client

class TradingLogic:
    def __init__(self, client: Client):
        self.client = client

    def get_trading_limits(self, symbol: str):
            info = self.client.get_symbol_info(symbol)
            for filter in info['filters']:
                if filter['filterType'] == 'LOT_SIZE':
                    min_qty = float(filter['minQty'])
                    step_size = float(filter['stepSize'])
                    return min_qty, step_size
            return None, None

    def get_account_info(self):
        return self.client.get_account()

    def get_current_price(self, symbol: str):
        ticker = self.client.get_symbol_ticker(symbol=symbol)
        return float(ticker['price'])

    def get_order_book(self, symbol: str, limit: int = 5):
        return self.client.get_order_book(symbol=symbol, limit=limit)

    # MARKET BUY & SELL
    def place_market_buy_order(self, symbol: str, quantity: float):
        order = self.client.create_order(
            symbol=symbol,
            side=Client.SIDE_BUY,
            type=Client.ORDER_TYPE_MARKET,
            quantity=quantity
        )
        return order

    def place_market_sell_order(self, symbol: str, quantity: float):
        order = self.client.create_order(
            symbol=symbol,
            side=Client.SIDE_SELL,
            type=Client.ORDER_TYPE_MARKET,
            quantity=quantity
        )
        return order  

    # LIMIT BUY & SELL
    def place_limit_buy_order(self, symbol: str, quantity: float, price: float):
        order = self.client.create_order(
            symbol=symbol,
            side=Client.SIDE_BUY,
            type=Client.ORDER_TYPE_LIMIT,
            quantity=quantity,
            price=price,
            timeInForce='GTC'  # Good 'Til Canceled
        )
        return order

    def place_limit_sell_order(self, symbol: str, quantity: float, price: float):
        order = self.client.create_order(
            symbol=symbol,
            side=Client.SIDE_SELL,
            type=Client.ORDER_TYPE_LIMIT,
            quantity=quantity,
            price=f"{price:.8f}",  # Formatta il prezzo come stringa
            timeInForce=Client.TIME_IN_FORCE_GTC  # Imposta il timeInForce
        )
        return order

    # CALCULATE PROFIT
    def calculate_profit(self, buy_price: float, sell_price: float, quantity: float, buy_fee: float, sell_fee: float):
            """
            Calcola il profitto di una transazione.

            Args:
                buy_price (float): Prezzo a cui è stato acquistato il token.
                sell_price (float): Prezzo a cui viene venduto il token.
                quantity (float): Quantità del token.
                buy_fee (float): Commissione pagata durante l'acquisto.
                sell_fee (float): Commissione pagata durante la vendita.

            Returns:
                float: Il profitto netto della transazione.
            """
            # Ricavo totale dalla vendita meno le commissioni di vendita
            total_revenue = (sell_price * quantity) - sell_fee

            # Costo totale dell'acquisto più le commissioni di acquisto
            total_cost = (buy_price * quantity) + buy_fee

            # Profitto netto
            profit = total_revenue - total_cost

            return profit