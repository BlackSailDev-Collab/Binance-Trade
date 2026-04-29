import os
from dotenv import load_dotenv
from binance.client import Client
from binance.exceptions import BinanceAPIException
from trading_logic import TradingLogic
from terminal_ui import TerminalUI
from open_orders import OpenOrders
from lot_size import get_lot_size_info
from fee_calculator import FeeCalculator

load_dotenv()

API_KEY = os.getenv('BINANCE_API_KEY')
API_SECRET = os.getenv('BINANCE_API_SECRET')

def get_valid_input(prompt: str, is_price: bool = False):
    while True:
        user_input = input(prompt)
        try:
            value = float(user_input)
            if value < 0:
                print("Il valore deve essere positivo. Riprova.")
                continue
            if is_price and (value <= 0 or '.' not in user_input):
                print("Il prezzo deve essere un numero positivo con almeno un punto decimale. Riprova.")
                continue
            return value
        except ValueError:
            print("Input non valido. Riprova.")

def is_valid_order(amount, price, min_notional):
    return (amount * price) >= min_notional

def get_order_type_choice():
    print("Scegli il tipo di ordine:")
    print("1. Ordine MARKET")
    print("2. Ordine LIMIT")
    print("0. Torna indietro")
    return input("Seleziona un'opzione: ")

def get_fee_payment_choice():
    print("Scegli come pagare le commissioni:")
    print("1. Paga le commissioni in BNB (con sconto)")
    print("2. Paga le commissioni con il token della coppia (es. PEPE)")
    print("0. Torna indietro")
    return input("Seleziona un'opzione: ")

def main():
    client = Client(API_KEY, API_SECRET)
    trading_logic = TradingLogic(client)
    ui = TerminalUI()
    open_orders_manager = OpenOrders(client, ui)
    
    symbol = 'PEPEUSDT'
    min_qty, step_size = get_lot_size_info(client, symbol)

    buy_price = 0.0
    buy_fee = 0.0

    while True:
        ui.clear_screen()
        ui.print_header("Applicazione di Trading Binance")

        try:
            account_info = trading_logic.get_account_info()
            price = trading_logic.get_current_price(symbol)
            ui.print_account_info(account_info, price)
            ui.print_current_price(symbol, price)

            order_book = trading_logic.get_order_book(symbol)
            ui.print_order_book(order_book)
            open_orders_manager.display_open_orders(symbol)
            
        except BinanceAPIException as e:
            ui.print_error(f"Errore API Binance: {e}")

        choice = ui.get_user_choice()
        if choice == '1':  # Acquista PEPE
            while True:
                order_type = get_order_type_choice()
                if order_type == '0':
                    print("Tornando al menu principale...")
                    break  # Torna al menu principale

                amount = ui.get_input("Inserisci la quantità di PEPE da acquistare: ")
                amount = float(amount)

                fee_payment_choice = get_fee_payment_choice()
                if fee_payment_choice == '0':
                    print("Tornando indietro...")
                    continue  # Torna al passo precedente

                pay_fee_with_token = fee_payment_choice == '2'
                use_bnb_discount = fee_payment_choice == '1'
                
                fee_calculator = FeeCalculator(
                    use_bnb_discount=use_bnb_discount, 
                    is_usdc=False, 
                    is_maker=True, 
                    pay_fee_with_token=pay_fee_with_token
                )

                if order_type == '1':  # Ordine di market
                    order = trading_logic.place_market_buy_order(symbol, amount)
                    total_cost = fee_calculator.calculate_total_cost(amount, price, is_buy=True)
                    commission_cost = fee_calculator.calculate_fee(total_cost)

                    buy_price = price
                    buy_fee = commission_cost

                    profit = trading_logic.calculate_profit(buy_price, price, amount, buy_fee, 0)
                    ui.print_order_details(order)
                    ui.print_profit(profit)
                    break
                
                elif order_type == '2':  # Ordine limit
                    price = ui.get_input("Inserisci il prezzo limite di acquisto: ")
                    price = float(price)
                    order = trading_logic.place_limit_buy_order(symbol, amount, f"{price:.8f}")
                    total_cost = fee_calculator.calculate_total_cost(amount, price, is_buy=True)
                    commission_cost = fee_calculator.calculate_fee(total_cost)

                    buy_price = price
                    buy_fee = commission_cost

                    profit = trading_logic.calculate_profit(buy_price, price, amount, buy_fee, 0)
                    ui.print_order_details(order)
                    ui.print_profit(profit)
                    break

        elif choice == '2':  # Vendi PEPE
            while True:
                order_type = get_order_type_choice()
                if order_type == '0':
                    print("Tornando al menu principale...")
                    break

                amount = ui.get_input("Inserisci la quantità di PEPE da vendere: ")
                amount = float(amount)

                min_qty, step_size = trading_logic.get_trading_limits(symbol)

                if amount < min_qty:
                    print(f"La quantità deve essere almeno {min_qty:.8f} PEPE.")
                    continue
                elif amount % step_size != 0:
                    print(f"La quantità deve essere un multiplo di {step_size:.8f} PEPE.")
                    continue
                else:
                    amount = round(amount / step_size) * step_size

                fee_payment_choice = get_fee_payment_choice()
                if fee_payment_choice == '0':
                    print("Tornando indietro...")
                    continue  # Torna al passo precedente

                pay_fee_with_token = fee_payment_choice == '2'
                use_bnb_discount = fee_payment_choice == '1'

                fee_calculator = FeeCalculator(
                    use_bnb_discount=use_bnb_discount, 
                    is_usdc=False, 
                    is_maker=False, 
                    pay_fee_with_token=pay_fee_with_token
                )

                if order_type == '1':  # Ordine di market
                    order = trading_logic.place_market_sell_order(symbol, amount)
                    total_revenue = fee_calculator.calculate_total_revenue(amount, price)
                    commission_cost = fee_calculator.calculate_fee(total_revenue)

                    profit = trading_logic.calculate_profit(buy_price, price, amount, buy_fee, commission_cost)
                    ui.print_order_details(order)
                    ui.print_profit(profit)
                    break
                elif order_type == '2':  # Ordine limit
                    price = get_valid_input("Inserisci il prezzo limite di vendita: ", is_price=True)
                    min_notional = 1.0  # Sostituisci con il valore corretto per PEPE/USDT

                    if is_valid_order(amount, price, min_notional):
                        order = trading_logic.place_limit_sell_order(symbol, amount, price)
                        total_revenue = fee_calculator.calculate_total_revenue(amount, price)
                        commission_cost = fee_calculator.calculate_fee(total_revenue)

                        profit = trading_logic.calculate_profit(buy_price, price, amount, buy_fee, commission_cost)
                        ui.print_order_details(order)
                        ui.print_profit(profit)
                    else:
                        print(f"Errore: il valore totale dell'ordine ({amount * price:.8f} USDT) è inferiore al minimo richiesto di {min_notional} USDT.")
                    break

        elif choice == '3':  # Cancella ordini
            cancel_choice = ui.get_input("Vuoi cancellare (1) un ordine specifico o (2) tutti gli ordini? ")
            if cancel_choice == '1':
                order_id = ui.get_input("Inserisci l'ID dell'ordine da cancellare: ")
                open_orders_manager.cancel_order(symbol, int(order_id))
            elif cancel_choice == '2':
                open_orders_manager.cancel_all_orders(symbol)

        elif choice == '4':  # Esci
            break

    print("Grazie per aver utilizzato l'applicazione di trading")

if __name__ == "__main__":
    main()
