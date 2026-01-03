pet = input("Enter a pet's species: ")
year_of_pet = eval(input("Enter pet age: "))

if 0 == year_of_pet:
  print("Please enter valid pet age")
  exit()

if pet == "Dog" and year_of_pet <= 2:
    food_type = "Puppy food"
elif pet == "Cat" and year_of_pet >= 5:
  food_type = "Senior cat food"

print("Give ", food_type, "to your pet")

