count = 0

while True:
    height = int(input("Enter Your Height:"))
    if count >= 8:
            break
    if height >= 120 and height < 140:
        adult = input("Do You Have A Adult: ")
        if adult == "yes":
            print("Have A Nice Ride")
            count +=2 
        else:
            print("Not Allowed")
    if height >= 140:
        print("Have A Nice Ride")
        count +=1
    if height < 120:
        print("Not Allowed")

print("All Have A Nice Ride")