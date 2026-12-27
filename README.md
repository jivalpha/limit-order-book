# Limit Order Book Simulator

A Python program that matches buy and sell orders the way an exchange does. I built it to understand how markets work, and to test what happens to the spread when more people use market orders.

## How it works

- **Price-time priority:** the best price trades first. If prices are equal, the earliest order goes first.
- **Partial fills:** if only part of a limit order can trade, the rest waits in the book.
- **Cancellations:** a waiting order can be removed using its ID.
- **Market orders:** these trade straight away at the best prices available and never wait. Anything that can't be filled is dropped.

Prices are stored in whole cents to avoid decimal rounding errors.

## How to run it

You need Python 3, and matplotlib for the chart.

```
python3 -m pip install matplotlib
python3 test_order.py
python3 simulation.py
```

`test_order.py` runs the ten tests. `simulation.py` runs the experiment and draws the chart.

## What I found

For each setting, I simulated 200 markets of 100 random orders and measured the average spread (the gap between the best buy price and the best sell price).

| Market orders | Average spread (cents) |
|---|---|
| 0% | 2.43 |
| 10% | 2.75 |
| 20% | 2.98 |
| 30% | 3.25 |
| 40% | 3.51 |
| 50% | 3.52 |

![Spread chart](spread_chart.png)

The spread was about 45% wider when half the orders were market orders. Limit orders add prices to the book, while market orders take the best ones away.

## What it leaves out

- Orders are random. Real traders react to the market and to each other.
- When one side of the book is empty there is no spread, so those moments are skipped. This may make the effect look smaller than it is.
- It doesn't record trade prices, and there are no fees or delays.

## About this project

I wrote the code step by step while learning Python, with an AI tutor explaining ideas and reviewing my work.