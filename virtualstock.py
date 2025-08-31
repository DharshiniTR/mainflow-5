import numpy as np

def simulate_stock_price(start_price=100, days=100, mu=0.001, sigma=0.02):
    """
    Simulates stock prices using geometric Brownian motion (random walk with drift).
    
    :param start_price: Initial stock price
    :param days: Number of trading days to simulate
    :param mu: Expected return (drift)
    :param sigma: Volatility (standard deviation of returns)
    :return: List of simulated stock prices
    """
    prices = [start_price]
    for _ in range(days):
        # Daily return as random draw from normal distribution with mean mu and std deviation sigma
        daily_return = np.random.normal(mu, sigma)
        new_price = prices[-1] * (1 + daily_return)
        prices.append(max(new_price, 0))  # Price cannot go below 0
    return prices

# Example usage
simulated_prices = simulate_stock_price()
print(simulated_prices)
