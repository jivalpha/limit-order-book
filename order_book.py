from dataclasses import dataclass
@dataclass
class Order:
    side: str
    price: int
    quantity: int
    arrival_time: int
    order_id: int

def match_orders(buy_order, sell_order):
    if buy_order.price >= sell_order.price and buy_order.quantity > 0 and sell_order.quantity > 0:
        traded = min(sell_order.quantity, buy_order.quantity)
        sell_order.quantity = sell_order.quantity - traded
        buy_order.quantity = buy_order.quantity - traded
        


def get_priority(sell):
    return sell.price, sell.arrival_time

def get_buy_priority(buy):
    return (-buy.price, buy.arrival_time)


def match_buy(buy_order, sells):
    sells.sort(key=get_priority)
    for sell in sells:
        match_orders(buy_order, sell)


def match_sell(sell_order, buys):
    buys.sort(key=get_buy_priority)
    for buy in buys:
        match_orders(buy, sell_order)


class OrderBook:
    def __init__(self):
        self.buy_orders = []
        self.sell_orders = []

    def add_order(self, order):
        if order.side == "Buy":
            match_buy(order, self.sell_orders)
            self.remove_finished()
            if order.quantity > 0:
                self.buy_orders.append(order)

        elif order.side == "Sell":
            match_sell(order, self.buy_orders)
            self.remove_finished()
            if order.quantity > 0:
                self.sell_orders.append(order)

    
    def remove_finished(self):
        waiting = []
        for o in self.sell_orders:
            if o.quantity > 0:
                waiting.append(o)
        self.sell_orders = waiting
        waiting_buys = []
        for o in self.buy_orders:
            if o.quantity > 0:
                waiting_buys.append(o)
        self.buy_orders = waiting_buys

    def cancel_order(self, order_id):
        waiting = []
        for o in self.sell_orders:
            if o.order_id != order_id:
                waiting.append(o)
        self.sell_orders = waiting
        waiting_buys = []
        for o in self.buy_orders:
            if o.order_id != order_id:
                waiting_buys.append(o)
        self.buy_orders = waiting_buys

    def add_market_order(self, order):
        if order.side == "Buy":
            order.price = float('inf')
            match_buy(order, self.sell_orders)
            self.remove_finished()
        elif order.side == "Sell":
            order.price = 0
            match_sell(order, self.buy_orders)
            self.remove_finished()


    def get_spread(self):
        if len(self.buy_orders) == 0 or len(self.sell_orders) == 0:
            return None
            
        self.buy_orders.sort(key=get_buy_priority)
        best_bid = self.buy_orders[0].price
        self.sell_orders.sort(key=get_priority)
        best_ask = self.sell_orders[0].price
        return best_ask - best_bid
    