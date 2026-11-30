class Cashier:
    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n=n
        self.d=discount
        self.c=0
        self.p={}
        for i in range(len(products)):
            self.p[products[i]]=prices[i]
    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.c+=1
        t=0
        for i in range(len(product)):
            t+=self.p[product[i]]*amount[i]
        if self.c%self.n==0:
            t=t*((100-self.d)/100)
        return t
