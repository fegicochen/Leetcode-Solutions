class StockSpanner:

    def __init__(self):
        self.prices = []
        

    def next(self, price: int) -> int:
        if not self.prices:
            self.prices.append((price,1))
            return 1

        curr_span = 1
        while self.prices and price >= self.prices[-1][0]:
            _, span = self.prices.pop()
            curr_span += span

        self.prices.append((price,curr_span))
        return curr_span


# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)

"""
prices = [(100,1),(80,1),(60,1),(70)]

price = 70

if not prices:
    prices.append((price,1))
    return 1

curr_span = 1
while price >= prices[-1][0]:
    _, span = prices.pop()
    curr_span += span

prices.append((price,curr_span))
return curr_span


"""