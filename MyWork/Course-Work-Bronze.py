import random
score = 0

for question in range(1,11):
    random1 = random.randint(1,12)
    random2 = random.randint(1,12)
    n3 = random1*random2
    ans = int(input("What is " + str(random1) + " Times " + str(random2) + ": "))
    if ans == n3:
        print("Correct")
        score +=1 
    else:
        print("Incorrect, It Was", n3)

print("Your Score Is", score,"/10")
