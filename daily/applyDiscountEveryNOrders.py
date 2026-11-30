class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.curr = 1
        self.discount = discount
        self.prices = {prod : pri for prod, pri in zip(products, prices)}

    def getBill(self, product: list[int], amount: list[int]) -> float:
        bill = 0
        
        for i in range(len(product)):
            bill += self.prices[product[i]] * amount[i]

        if self.curr % self.n == 0:
            bill = bill * ((100 - self.discount) / 100)
        
        self.curr += 1
        
        return bill
        


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)
