from order_book import Order, match_orders, match_buy, match_sell, OrderBook

def test_order_matching():
    sell_order = Order(side="Sell", price=1002, quantity=5, arrival_time=1, order_id=1)
    buy_order = Order(side="Buy", price=1002, quantity=2, arrival_time=2, order_id=2)
    match_orders(buy_order, sell_order)
    assert sell_order.quantity == 3
    assert buy_order.quantity == 0

test_order_matching()
print("Test passed: Order matching works correctly.")

def test_no_trade():
    sell_order = Order(side="Sell", price=1002, quantity=5, arrival_time=1, order_id=1)
    buy_order = Order(side="Buy", price=1000, quantity=2, arrival_time=2, order_id=2)
    match_orders(buy_order, sell_order)
    assert sell_order.quantity == 5
    assert buy_order.quantity == 2

test_no_trade()
print("Test passed: No trade occurs when prices don't match.")

def test_price_time_priority():
    seller_a = Order(side="Sell", price=1002, quantity=5, arrival_time=1, order_id=1)
    seller_b = Order(side="Sell", price=1001, quantity=3, arrival_time=2, order_id=2)
    seller_c = Order(side="Sell", price=1001, quantity=4, arrival_time=3, order_id=3)

    sells = [seller_c, seller_b, seller_a]

    buy_order = Order(side="Buy", price=1002, quantity=6, arrival_time=4, order_id=4)

    match_buy(buy_order, sells)
    assert buy_order.quantity == 0
    assert seller_b.quantity == 0
    assert seller_c.quantity == 1
    assert seller_a.quantity == 5

test_price_time_priority()
print("Test passed: Price and time priority work correctly.")

def test_sell_price_time_priority():
    buyer_x = Order(side="Buy", price=1000, quantity=5, arrival_time=1, order_id=1)
    buyer_y = Order(side="Buy", price=1001, quantity=3, arrival_time=2, order_id=2)
    buyer_z = Order(side="Buy", price=1001, quantity=4, arrival_time=3, order_id=3)

    buys = [buyer_z, buyer_y, buyer_x]

    sell_order = Order(side="Sell", price=1000, quantity=6, arrival_time=4, order_id=4)

    match_sell(sell_order, buys)
    assert sell_order.quantity == 0
    assert buyer_y.quantity == 0
    assert buyer_z.quantity == 1
    assert buyer_x.quantity == 5

test_sell_price_time_priority()
print("Test passed: Sell price and time priority work correctly.")

def test_order_book_add_order():
    book = OrderBook()
    sell_order = Order(side="Sell", price=1002, quantity=5, arrival_time=1, order_id=1)
    buy_order = Order(side="Buy", price=1002, quantity=8, arrival_time=2, order_id=2)
    book.add_order(sell_order)
    book.add_order(buy_order)
    assert buy_order.quantity == 3
    assert len(book.buy_orders) == 1
    assert len(book.sell_orders) == 0

test_order_book_add_order()
print("Test passed: OrderBook add_order works correctly.")


def test_finished_buyer_removed():
    book = OrderBook()
    buy_order = Order(side="Buy", price=1002, quantity=3, arrival_time=1, order_id=1)
    sell_order = Order(side="Sell", price=1002, quantity=3, arrival_time=2, order_id=2)
    book.add_order(buy_order)
    book.add_order(sell_order)
    assert len(book.buy_orders) == 0
    assert len(book.sell_orders) == 0

test_finished_buyer_removed()
print("Test passed: Finished buyer is removed from OrderBook.")

def test_cancel_order():
    book = OrderBook()
    seller_a= Order(side="Sell", price=1002, quantity=5, arrival_time=1, order_id=1)
    seller_b = Order(side="Sell", price=1003, quantity=3, arrival_time=2, order_id=2)
    buyer = Order(side="Buy", price=1000, quantity=4, arrival_time=3, order_id=3)
    book.add_order(seller_a)
    book.add_order(seller_b)
    book.add_order(buyer)
    book.cancel_order(2)
    assert len(book.sell_orders) == 1
    assert len(book.buy_orders) == 1
    assert book.sell_orders[0].order_id == 1

test_cancel_order()
print("Test passed: Cancel order works correctly.")

def test_market_buy():
    book = OrderBook()
    seller_a = Order(side="Sell", price=1002, quantity=5, arrival_time=1, order_id=1)
    seller_b = Order(side="Sell", price=1003, quantity=3, arrival_time=2, order_id=2)
    market_buy_order = Order(side="Buy", price=0, quantity=10, arrival_time=3, order_id=3)
    book.add_order(seller_a)
    book.add_order(seller_b)
    book.add_market_order(market_buy_order)
    assert market_buy_order.quantity == 2
    assert len(book.sell_orders) == 0
    assert len(book.buy_orders) == 0

test_market_buy()
print("Test passed: Market buy order works correctly.")

def test_market_sell():
    book = OrderBook()
    buyer_a = Order(side="Buy", price=1001, quantity=5, arrival_time=1, order_id=1)
    buyer_b = Order(side="Buy", price=1000, quantity=3, arrival_time=2, order_id=2)
    market_sell_order = Order(side="Sell", price=0, quantity=6, arrival_time=3, order_id=3)
    book.add_order(buyer_a)
    book.add_order(buyer_b)
    book.add_market_order(market_sell_order)
    assert market_sell_order.quantity == 0
    assert len(book.buy_orders) == 1
    assert len(book.sell_orders) == 0
    assert buyer_b.quantity == 2

test_market_sell()
print("Test passed: Market sell order works correctly.")

def test_get_spread():
    book = OrderBook()
    assert book.get_spread() is None
    buyer_a = Order(side="Buy", price=998, quantity=5, arrival_time=1, order_id=1)
    buyer_b = Order(side="Buy", price=1000, quantity=5, arrival_time=2, order_id=2)
    seller_a = Order(side="Sell", price=1003, quantity=5, arrival_time=3, order_id=3)
    seller_b = Order(side="Sell", price=1001, quantity=5, arrival_time=4, order_id=4)
    book.add_order(buyer_a)
    book.add_order(buyer_b)
    book.add_order(seller_a)
    book.add_order(seller_b)
    spread = book.get_spread()
    assert spread == 1

test_get_spread()
print("Test passed: get_spread works correctly.")
