'''Problem Statement
Take names separated by spaces.
Remove duplicate names while preserving the first occurrence.
Eg1: Rahul Amit Rahul Neha Amit
op: Rahul Amit Neha'''
names=input("enter names sepearated by space:")
sp_name=names.split()
lst=[]
for word in sp_name:
    if word not in lst:
        lst.append(word)

print(" ".join(lst))

