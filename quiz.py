print ("Welcome to my computer quiz!")

playing = input("Do you want to play? ")

if playing.lower() != "yes":
    quit()

print("Okay! Let's Play! :)")
score = 0

answer = input("What does GHG stands for?")
if answer.lower() == "greenhouse gas":
    print('Correct!')
    score += 1
else:
    print("Incorrect!")

answer = input("What does ESG stands for?")
if answer.lower() == "enviromental, social and governance":
    print('Correct!')
    score += 1
else:
    print("Incorrect!")

answer = input("What does EIA stands for?")
if answer.lower() == "environmental impact assessment":
    print('Correct!')
    score += 1
else:
    print("Incorrect!")

answer = input("What does TBL stands for?")
if answer.lower() == "triple bottom line":
    print('Correct!')
    score += 1
else:
    print("Incorrect!")

answer = input("What does HVAC stands for?")
if answer.lower() == "heating, ventilation and air conditioning":
    print('Correct!')
    score += 1
else:
    print("Incorrect!")

print("You got " + str(score) + " questions correct!")
print("You got " + str((score/4)* 100) + "%.")
