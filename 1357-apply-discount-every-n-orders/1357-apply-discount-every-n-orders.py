class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n=n
        self.discount=discount
        self.products=products
        self.prices=prices
        self.curcus=0
        self.price_map = dict(zip(products, prices))
    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.curcus+=1
        total=0
        for p,a in zip(product,amount):
            total+=self.price_map[p]*a
        if self.curcus%self.n==0:
            total=total*((100-self.discount)/100)
        return total


        


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)