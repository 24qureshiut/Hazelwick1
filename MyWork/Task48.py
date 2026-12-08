
height = int(input("Enter Your Triangle's Height: "))

for row in range(1, height+1):
    for star in range(row):
        print("*", end=" ")
    print()
