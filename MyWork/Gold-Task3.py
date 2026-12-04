diceguess = int(input("Enter Your Number Between 1-12 Including: "))
count = 0
for dice1 in range(1,7):
    for dice2 in range(1,7):
        if dice1+dice2 == diceguess:
            print(dice1," + ", dice2)
            count +=1
print("There Are", count,"ways to roll",diceguess)
print("That Is", count,"Of 36")
