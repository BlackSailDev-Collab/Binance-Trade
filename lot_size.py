from binance.client import Client

def get_lot_size_info(client: Client, symbol: str):
    info = client.get_symbol_info(symbol)
    filters = info['filters']
    for f in filters:
        if f['filterType'] == 'LOT_SIZE':
            min_qty = float(f['minQty'])
            step_size = float(f['stepSize'])
            return min_qty, step_size
    return None, None
