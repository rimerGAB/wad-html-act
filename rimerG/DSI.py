
#print('----------------------------------\n\n')
#name=input('What is your name? : ')
#print('hello mr.'+name)

print('\n\n_______________________\n\n')
print('\n\nLowerLeft\n\n')

rows = 5
for i in range (rows):
    for p in range(i+1):
      print("*",end="")
    print()
   

print('\n\nUpperLeft\n\n')
for x in range (rows ,0,-1):
 print("*"*x)
  
print('\n\nlowerRight\n\n')

print('\n\n_______________________\n\n')

for i in range(1,6):
 print(" "*(5-i),i*"*")

print('\n\n_______________________\n\n')

print('\n\nUpperRight\n\n')
for i in range(1,6):
 print(" "*(0+i),"*"*(6-i))

print('\n\n_______________________\n\n')

print('\n\nPyramid\n\n')
for i in range(5):
  print(" "*(5-i), end=" ")
  for j in range(i+1):
    print("*",end=" ")
  print(" ")
