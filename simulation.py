import random
import matplotlib.pyplot as plt
from order_book import OrderBook, Order

def make_random_order(number):
    side = random.choice(["Buy", "Sell"])
    price = random.randint(995, 1005)
    quantity = random.randint(1, 10)
    return Order(side=side, price=price, quantity=quantity, arrival_time=number, order_id=number)

def run_simulation(market_share):
    spreads =[]

    book = OrderBook()
    for i in range(1, 101):
        order = make_random_order(i)
        if random.random() < market_share:
            book.add_market_order(order)
        else:
            book.add_order(order)
        spread = book.get_spread()
        if spread is not None:
            spreads.append(spread)
    return sum (spreads) / len(spreads)

def average_of_runs(market_share):
    results = []
    for i in range(200):
        result = run_simulation(market_share)
        results.append(result)
    return sum(results) / len(results)

shares = [0, 0.1, 0.2, 0.3, 0.4, 0.5]
averages = []

for share in shares:
    average = average_of_runs(share)
    print(share, average)
    averages.append(average)


plt.plot(shares, averages, marker="o")
plt.xlabel("Share of market orders")
plt.ylabel("Average spread (cents)")
plt.title("Spread gets wider with more market orders")
plt.savefig("spread_chart.png")
plt.show()