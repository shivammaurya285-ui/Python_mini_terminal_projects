'''
Problem 6 : Password Validator
Problem Statement
A password is valid if it contains
minimum 8 characters
at least one uppercase letter
at least one lowercase letter
at least one digit
Display
Strong Password
or
Weak Password

'''
while True:
  password = input("Enter a strong pass: ")
  upper = False
  lower = False
  digit = False
  n = len(password)

  for c in password:
    if c.islower():
      lower = True
    elif c.isupper():
      upper = True
    elif c.isdigit():
      digit = True

  if n >= 8 and upper and lower and digit:
    print("strong password")
    break
  else:
    print("weak password . try again\n")

