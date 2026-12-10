'''Take item names and prices for 5 products.
Store
item names in one list
prices in another list
Display
total bill amount
highest priced item
lowest priced item'''
i=1
lst_item=[]
lst_price=[]
item_price={}
while i<6:
    item=input(f"enter the item number {i} : ")
    price=float(input(f"enter the price of {item} :"))
    lst_item.append(item)
    lst_price.append(price)
    item_price[item]=price
    i+=1


# total bill amount 
total_bill=0
for value in item_price.values():
    total_bill+=value
print("the total bill is :  ",total_bill)


#highest priced and lowest priced item
highest=0
highest_item={}
lowest_item={}
lowest=0
for pair in item_price.items():
    if pair[1]>highest:
        highest=pair[1]
        highest_item={pair[0]:pair[1]}
    elif pair[1]==highest:
        highest_item.update({pair[0]:pair[1]})
lowest=highest
for pair in item_price.items():
    if pair[1]<lowest:
        lowest=pair[1]
        lowest_item={pair[0]:pair[1]}
    elif pair[1]==lowest:
        lowest_item.update({pair[0]:pair[1]})

print(f" the highest priced item is : {highest_item}")
print(f"the lowest priced item is {lowest_item}")



        




    



    
