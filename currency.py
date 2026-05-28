class Currency:
    
    def __init__(self, amount="0.00", denomination="USD"):
        self.convTable = {'USD': 1.00,
                          'EUR': 1.164943,
                          'GBP': 1.344336,
                          'CAD': 0.725564}
        self.amount = round(amount, 2)
        self.denom = denomination


    def __str__(self):
        return f"{self.amount} {self.denom}"
    

    def __eq__(self, other):
        otherOrigDenom = other.denom
        if not isinstance(other, type(self)):
            return False
        if other.denom != self.denom:
            print("Check 1")
            other.convert(self.denom)
        if other.amount != self.amount:
            print("Check 2")
            other.convert(otherOrigDenom)
            return False
        print("Check 3")
        other.convert(otherOrigDenom)
        return True


    def convert(self, newDenom):
        if newDenom.upper() not in self.convTable.keys():
            print("Unrecognized denomination!")
        else:
            amountInUSD = self.amount * self.convTable[self.denom]
            self.amount = round((amountInUSD / self.convTable[newDenom]), 2)
            self.denom = newDenom.upper()


    def __add__(self, other):
        if isinstance(other, type(self)):
            if other.denom == self.denom:
                newAmount = self.amount + other.amount
                return Currency(newAmount, self.denom)
            else:
                otherOrigDenom = other.denom
                other.convert(self.denom)
                newAmount = self.amount + other.amount
                other.convert(otherOrigDenom)
                return Currency(newAmount, self.denom)
        elif isinstance(other, int) or isinstance(other, float):
            newAmount = self.amount + other
            return Currency(newAmount, self.denom)
        else:
            raise ValueError(f"{type(other)} cannot be added to {type(self)} object")
    