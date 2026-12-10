'''Problem Statement
Take a sentence as input.
Display how many times each word appears.
Eg1: python is fun python is easy
op: python - 2, is - 2 , easy - 1, fun - 1'''
sentence=input("enter a sentence :")
splitted_sen=sentence.split()
print(splitted_sen)

freq={}
for word in splitted_sen:
    if word not in freq:
        freq[word]=1
    else:
        freq[word]+=1

print(freq)
