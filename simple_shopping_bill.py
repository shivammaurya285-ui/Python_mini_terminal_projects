
prices=[]
names=[]
for i in range(5):
    name=input("enter the product:")
    price=int(input("enter the price:"))

    names.append(name)
    prices.append(price)

print(names)
print(prices)

#total bill

total_bill=sum(prices)

#max price and min price

max_price=prices[0]
max_product=" "
min_price=prices[0]
min_product=" "

for i in range(5):
    if prices[i]>max_price:
        max_price=prices[i]
        max_product=names[i]
    elif prices[i]<min_price:
        min_price=prices[i]
        min_product=names[i]


print("total bill = ",total_bill)
print(f"maximum priced product is {max_product} and price is {max_price}")
print(f"minimum prcied product is {min_product} and price is {min_price}")