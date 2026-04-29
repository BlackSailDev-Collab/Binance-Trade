from binance.client import Client
from terminal_ui import TerminalUI
from fee_calculator import FeeCalculator

class OpenOrders:
    def __init__(self, client: Client, ui: TerminalUI):
        self.client = client
        self.ui = ui
        self.fee_calculator = FeeCalculator(use_bnb_discount=False, is_usdc=False, is_maker=True)

    def get_open_orders(self, symbol: str):
        return self.client.get_open_orders(symbol=symbol)

    def display_open_orders(self, symbol: str):
        orders = self.get_open_orders(symbol)
        if orders:
            self.ui.print_header("Ordini aperti")
            for order in orders:
                # Calcola la commissione
                base_fee = self.fee_calculator.calculate_fee(float(order['origQty']))
                
                commission_cost = float(order['price']) * base_fee
                # Usa print_order_details per visualizzare i dettagli dell'ordine
                self.ui.print_order_details(order, commission_cost=commission_cost)

                print("-" * 30)
        else:
            print("Nessun ordine aperto.")

    def cancel_order(self, symbol: str, order_id: int):
        try:
            response = self.client.cancel_order(symbol=symbol, orderId=order_id)
            self.ui.print_header(f"Ordine {order_id} cancellato con successo.")
            return response
        
        except Exception as e:
            self.ui.print_error(f"Errore nella cancellazione dell'ordine: {e}")

    def cancel_all_orders(self, symbol: str):
        try:
            orders = self.get_open_orders(symbol)
            for order in orders:
                self.cancel_order(symbol, order['orderId'])
            self.ui.print_header("Tutti gli ordini aperti sono stati cancellati.")
        except Exception as e:
            self.ui.print_error(f"Errore nella cancellazione degli ordini: {e}")