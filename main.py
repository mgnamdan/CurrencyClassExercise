from currency import Currency




def main():
    testCurr = Currency(1.00, 'USD')
    testCurr2 = Currency(3.76, 'EUR')
    
    print(testCurr + 13)
    print(testCurr + 16.78)
    print(testCurr + testCurr2)



main()
