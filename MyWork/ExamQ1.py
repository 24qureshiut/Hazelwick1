height = int(input("Enter Your Height: "))
count = 0
while count <= 8:
    if height < 140 and height >= 120:
        ans = input(" Do You Have An Adult. Yes Or No: ")
        if ans == "yes":
            print("Have A Nice Ride")
            count = count+2
