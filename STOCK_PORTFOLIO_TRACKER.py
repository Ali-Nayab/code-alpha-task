# Hardcoded stock prices (dictionary)
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "MSFT": 330,
    "AMZN": 125
}

print("=== STOCK PORTFOLIO TRACKER ===")
print("Available stocks:")
for name in stock_prices:
    print(name, "- $" + str(stock_prices[name]))

portfolio = {}       # user ke stocks aur quantity yahan save hongi
total_investment = 0

while True:
    stock = input("\nStock ka naam likhein (khatam karne ke liye 'done' likhein): ").upper()

    # Agar user ne done likha to loop band
    if stock == "DONE":
        break

    # Check karna ke stock list mein hai ya nahi
    if stock not in stock_prices:
        print("Yeh stock list mein nahi hai. Dobara try karein.")
        continue

    # Quantity lena
    quantity = input("Quantity kitni hai? ")

    if not quantity.isdigit() or int(quantity) <= 0:
        print("Please sahi number likhein.")
        continue

    quantity = int(quantity)

    # Agar stock pehle se portfolio mein hai to quantity add karo
    if stock in portfolio:
        portfolio[stock] = portfolio[stock] + quantity
    else:
        portfolio[stock] = quantity

# Total calculate karna aur dikhana
print("\n=== AAPKA PORTFOLIO ===")

for stock in portfolio:
    quantity = portfolio[stock]
    price = stock_prices[stock]
    value = quantity * price
    total_investment = total_investment + value
    print(stock, "-", quantity, "x $" + str(price), "= $" + str(value))

print("-----------------------------")
print("Total Investment: $" + str(total_investment))

# File mein save karna (optional)
if len(portfolio) > 0:
    save = input("\nKya result file mein save karna hai? (yes/no): ").lower()

    if save == "yes":
        file = open("portfolio.txt", "w")
        file.write("=== STOCK PORTFOLIO ===\n")

        for stock in portfolio:
            quantity = portfolio[stock]
            price = stock_prices[stock]
            value = quantity * price
            file.write(stock + " - " + str(quantity) + " x $" + str(price) + " = $" + str(value) + "\n")

        file.write("-----------------------------\n")
        file.write("Total Investment: $" + str(total_investment) + "\n")
        file.close()

        print("Result 'portfolio.txt' mein save ho gaya!")
else:
    print("Aapne koi stock add nahi kiya.")