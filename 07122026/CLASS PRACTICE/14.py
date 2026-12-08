number = int(input("Enter the Number : "))
   
i = 1
while(i<101):
     if(i%5!=0):
        print(i,end=" ")
     if(number == i):
        break
     i+=1