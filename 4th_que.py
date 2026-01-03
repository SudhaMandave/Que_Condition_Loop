fruit_name = input("Enter your fruit name:")

if fruit_name == "Banana":
  banana_color = input("Enter your banana color:")
  if banana_color == "Green":
    fruit = "Unripe"
  elif banana_color == "Yellow":
    fruit = "Ripe"
  elif banana_color == "Brown":
    fruit = "Overripe"
  else:
    print("Enter valid color of Banana")
    exit()
  print("Banana is",fruit)
else:
  print("No inforamation about", fruit_name)