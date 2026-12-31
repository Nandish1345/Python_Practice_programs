# Best Time to Buy and Sell Stock

def stock(prices):
    min_price = prices[0]
    profit =0 
    
    for i in range(1, len(prices)):
        if prices[i] < min_price:
            min_price =prices[i]
        
        cur_profit = prices[i] - min_price
        
        if cur_profit > profit:
            profit = cur_profit
    
    return profit

prices = list(map(int, input("Enter a number to list : ").split()))
print(stock(prices))
