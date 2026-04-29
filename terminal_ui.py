import os
from colorama import init, Fore, Style

# Inizializza colorama
init(autoreset=True)

class TerminalUI:
    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')

    def print_header(self, text: str):
        print(f"{Fore.CYAN}{'=' * 50}")
        print(f"{Fore.YELLOW}{text.center(50)}")
        print(f"{Fore.CYAN}{'=' * 50}")

    def print_account_info(self, account_info: dict, current_price: float):
        print("\n" + Fore.MAGENTA + "Informazioni sull'account:")
        
        usdt_balance = next((asset for asset in account_info.get('balances', []) if asset['asset'] == 'USDT'), None)
        if usdt_balance:
            print(f"{Fore.GREEN}Saldo USDT: {usdt_balance['free']} USDT")

        pepe_balance = next((asset for asset in account_info.get('balances', []) if asset['asset'] == 'PEPE'), None)
        if pepe_balance:
            pepe_amount = float(pepe_balance['free'])
            pepe_value_usdt = pepe_amount * current_price
            print(f"{Fore.GREEN}Saldo PEPE: {pepe_amount:.2f} PEPE")
            print(f"{Fore.GREEN}Valore equivalente in USDT: {pepe_value_usdt:.8f} USDT")
        else:
            print(f"{Fore.RED}Saldo PEPE non disponibile")

    def print_current_price(self, symbol: str, price: float):
        print(f"\n{Fore.BLUE}Prezzo attuale di {symbol}: {price:.8f} USDT")

    def print_order_book(self, order_book: dict):
        print("\n" + Fore.YELLOW + "Order Book:")
        print(f"{Fore.GREEN}Offerte di acquisto (Bids):")
        for bid in order_book['bids'][:5]:
            print(f"{Fore.GREEN}Prezzo: {bid[0]}, Quantità: {bid[1]}")
        print(f"{Fore.RED}Offerte di vendita (Asks):")
        for ask in order_book['asks'][:5]:
            print(f"{Fore.RED}Prezzo: {ask[0]}, Quantità: {ask[1]}")
        print(Style.RESET_ALL)  # Resetta lo stile dopo l'order book

    def print_error(self, message: str):
        print(f"\n{Fore.RED}Errore: {message}{Style.RESET_ALL}")

    def get_user_choice(self):
        print("\n" + Fore.YELLOW + "Opzioni:")
        print(f"{Fore.CYAN}1. Acquista PEPE")
        print(f"{Fore.CYAN}2. Vendi PEPE")
        print(f"{Fore.CYAN}3. Cancella Ordini")
        print(f"{Fore.CYAN}4. Esci")
        return input(f"{Fore.YELLOW}Seleziona un'opzione: ")

    def get_input(self, prompt: str):
        return input(f"{Fore.YELLOW}{prompt}{Style.RESET_ALL}")

    """     def get_valid_input(self, prompt: str, is_price: bool = False):
            while True:
                user_input = input(f"{Fore.YELLOW}{prompt}{Style.RESET_ALL}")
                if user_input.lower() == 'back':  # Comando per tornare indietro
                    return None
                try:
                    value = float(user_input)
                    if value < 0:
                        print(f"{Fore.RED}Il valore deve essere positivo. Riprova.{Style.RESET_ALL}")
                        continue
                    if is_price and (value <= 0 or '.' not in user_input):
                        print(f"{Fore.RED}Il prezzo deve essere un numero positivo con almeno un punto decimale. Riprova.{Style.RESET_ALL}")
                        continue
                    return value
                except ValueError:
                    print(f"{Fore.RED}Input non valido. Riprova.{Style.RESET_ALL}")
    """
    def print_order_details(self, order: dict, commission_cost: float = 0):
        print("\n" + Fore.MAGENTA + "Dettagli dell'ordine:" + Style.RESET_ALL)
        print(f"{Fore.CYAN}ID Ordine: {order['orderId']}{Style.RESET_ALL}")
        print(f"{Fore.CYAN}Simbolo: {order['symbol']}{Style.RESET_ALL}")
        print(f"{Fore.CYAN}Lato: {order['side']}{Style.RESET_ALL}")
        print(f"{Fore.CYAN}Tipo: {order['type']}{Style.RESET_ALL}")
        print(f"{Fore.CYAN}Quantità: {order['origQty']}{Style.RESET_ALL}")
        print(f"{Fore.CYAN}Prezzo: {order['price']}{Style.RESET_ALL}")

        # Aggiungi il costo della commissione se presente
        if commission_cost > 0:
            print(f"{Fore.YELLOW}Costo della commissione: {commission_cost:.8f} USDT{Style.RESET_ALL}")

        print(Fore.GREEN + "----------------------------------" + Style.RESET_ALL)

    def print_profit(self, profit: float):
        """Stampa il profitto in base al valore fornito"""
        if profit > 0:
            print(f"{Fore.GREEN}Profitto: {profit:.8f} USDT{Style.RESET_ALL}")
        elif profit < 0:
            print(f"{Fore.RED}Perdita: {abs(profit):.8f} USDT{Style.RESET_ALL}")
        else:
            print(f"{Fore.YELLOW}Profitto: {profit:.8f} USDT (Nessun guadagno né perdita){Style.RESET_ALL}")
