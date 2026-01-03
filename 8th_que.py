password = input("Enter your password:")
pass_char = len(password)

if pass_char < 6:
  strength = "Weak"
elif pass_char <= 10:
  strength = "Medium"
else:
  strength = "Strong"

print("Password Strength is: ",strength)