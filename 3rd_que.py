number_table = int(input("Table number:"))

for i in range(1,11):
  if i == 5:
    continue
  number = number_table * i
  
  print(number_table, 'X', i, '=', number )
