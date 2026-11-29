class StockSpanner:

    def __init__(self):
        self.prices = []
        

    def next(self, price: int) -> int:
        curr_span = 1
        while self.prices and price >= self.prices[-1][0]:
            _, span = self.prices.pop()
            curr_span += span

        self.prices.append((price,curr_span))
        return curr_span
        # Time: O(1)


# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)

"""
prices = [(100,1),(85,6)]

price = 70

curr_span = 1
while self.prices and price >= prices[-1][0]:
    _, span = prices.pop()
    curr_span += span

prices.append((price,curr_span))
return curr_span

since it only adds and removes at most once per price, amortized O(1) per call
"""