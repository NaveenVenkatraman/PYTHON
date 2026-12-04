side_1 = int(input("Side 1 : "))
side_2 = int(input("Side 2 : "))
side_3 = int(input("Side 3 : "))

if(side_1 + side_2 > side_3 and side_2 + side_3 > side_1 and side_1 + side_3 > side_2):
    print("Valid triangle")
else:
    print("Not a Valid triangle")