class FeeCalculator:
    # Tassi di commissione standard per Binance
    STANDARD_MAKER_FEE = 0.001  # 0.1% Maker fee
    STANDARD_TAKER_FEE = 0.001  # 0.1% Taker fee
    BNB_DISCOUNT_RATE = 0.00075  # 25% di sconto con BNB
    USDC_MAKER_FEE = 0.00095  # 0.095% Maker fee per USDC
    USDC_TAKER_FEE = 0.00095  # 0.095% Taker fee per USDC
    USDC_BNB_MAKER_DISCOUNT_FEE = 0.0007125  # 0.07125% Maker fee con sconto BNB per USDC
    USDC_BNB_TAKER_DISCOUNT_FEE = 0.0007125  # 0.07125% Taker fee con sconto BNB per USDC

    def __init__(self, use_bnb_discount=False, is_usdc=False, is_maker=False, pay_fee_with_token=False):

        """
        :param use_bnb_discount: Boolean, True se si vuole usare lo sconto BNB.

        :param is_usdc: Boolean, True se si sta trattando USDC.

        :param is_maker: Boolean, True se l'ordine è maker, False se è taker.

        :param pay_fee_with_token: Boolean, True se si vuole pagare la fee con il token della coppia (es. PEPE).
        """

        self.use_bnb_discount = use_bnb_discount
        self.is_usdc = is_usdc  # Flag per indicare se stiamo usando USDC
        self.is_maker = is_maker  # Flag per indicare se è un ordine maker
        self.pay_fee_with_token = pay_fee_with_token  # Flag per indicare se le fee devono essere pagate con il token

    def get_fee_rate(self):

        """
        Restituisce il tasso di commissione in base alla configurazione (USDC, sconto BNB, maker/taker).
        """

        if self.is_usdc:
            if self.use_bnb_discount:
                return self.USDC_BNB_MAKER_DISCOUNT_FEE if self.is_maker else self.USDC_BNB_TAKER_DISCOUNT_FEE
            return self.USDC_MAKER_FEE if self.is_maker else self.USDC_TAKER_FEE
        
        elif self.use_bnb_discount:
            return self.BNB_DISCOUNT_RATE
        
        else:
            if self.pay_fee_with_token:
                return self.STANDARD_MAKER_FEE
            else:
                return self.STANDARD_MAKER_FEE

    def calculate_fee(self, amount: float):
        fee_rate = self.get_fee_rate()
        fee = amount * fee_rate
        print(f"Calcolo della commissione: {fee:.8f} PEPE su {amount:.8f} PEPE a un tasso di {fee_rate:.4%}")  # Aggiungi questa riga per debug
        return fee

    def calculate_total_cost(self, quantity: float, price: float, is_buy=True):

        """
        Calcola il costo totale dell'operazione includendo le commissioni.

        :param quantity: Quantità di token

        :param price: Prezzo per token

        :param is_buy: Boolean, True se si tratta di un ordine di acquisto, False se di vendita

        :return: Totale inclusa la commissione
        """

        total_cost = quantity * price
        fee = self.calculate_fee(total_cost)

        # Se paghiamo le fee con il token della coppia (es. PEPE) su un buy
        if self.pay_fee_with_token:
            if is_buy:
                # In un acquisto, paghiamo la fee in USDT
                return total_cost + fee
            else:
                # In una vendita, paghiamo la fee in PEPE, quindi la deduciamo dalla quantità venduta
                quantity_after_fee = quantity - (fee / price)
                return quantity_after_fee * price
        else:
            # Se paghiamo la fee in BNB o valuta base
            return total_cost + fee

    def calculate_total_revenue(self, quantity: float, price: float):
        """
        Calcola il ricavo totale della vendita sottraendo le commissioni.
        """
        total_revenue = quantity * price
        fee = self.calculate_fee(total_revenue)

        if self.pay_fee_with_token:
            # In una vendita, paghiamo la fee in PEPE (dedotta dal totale venduto)
            quantity_after_fee = quantity - (fee / price)
            return quantity_after_fee * price
        else:
            # Se paghiamo la fee in BNB o valuta base
            return total_revenue - fee
