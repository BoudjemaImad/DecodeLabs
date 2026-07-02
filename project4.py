score = 0 

answer1 = input("what is the capital of France: ").strip().lower()

if answer1 == "paris" :
        print("correct")
        score += 1
else : 
        print("The answer is wrong , it,s paris !")

answer2 = input("what is the planet closest to the Sun: ").strip().lower()

if answer2 == "Mercury":
    print("correct")
    score += 1
else : 
    print("The answer is wrong , it's Mercury")

answer3 = input("how many sides a triangle have: ")

if answer3 == "3" :
    print("correct")
    score += 1
else :
    print("The answer is wrong , it's 3 sides")

print("your final score is :", score/3)
