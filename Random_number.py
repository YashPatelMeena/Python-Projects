import random
#taking range's
firstno = int(input("Enter the First range:"))
lastno = int(input("Enter the last range:"))

choice=0
Pickno = [0,0,0,0,0]
outOfRange = False

if firstno > lastno:
     print("first number should be always smaller than the Last number.")
else:   
 choice = random.randint(firstno,lastno)  
 for i in range(5):
   Pickno[i] = int(input("Enter a random no. b/w the Range's:"))

for guess in Pickno:
  if guess < firstno or guess > lastno:
    outOfRange=True

    
if outOfRange == False and  choice in Pickno:
          print(choice,"You Won!!🎉")
else:
          print(choice,"You lose!!😢")  

   

  
