order_size = input("Enter order size:")
extra_shot = input("Do you want extra shot (yes or no):")

if extra_shot == "yes":
  extra_shot_value = True
else:
  extra_shot_value = False

if extra_shot_value:
  coffee = order_size + " coffee with an extra shot"
else:
  coffee = order_size + " coffee"

print("Order:", coffee)