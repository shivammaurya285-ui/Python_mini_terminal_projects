'''Problem Statement
Take a string as input from the user.
Display
Number of vowels
Number of consonants
Number of digits
Number of spaces'''
inp_string=input("enter string to count characters:")
#counting number of  spaces 
space=0
digit=0
vowels=0
consonent=0
for char in inp_string:
    if char == " ":
       space+=1
    elif char in "0123456789":
        digit+=1
    elif char in "aeouiAEOUI":
        vowels+=1
    elif char.isalpha():  # this will not count symbols
        consonent+=1

print("the number of digits  are :",digit )
print("the number of spaces are ",space)
print("the number of vowels are ",vowels)
print("the number of consonent are",consonent)

