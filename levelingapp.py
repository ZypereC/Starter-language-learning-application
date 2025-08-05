questions = [("What do you think 'hola' means?", "hello"),
             ("What does 'gracias' mean?", "thank you")]

questions_lvl2 = [("translate this word 'hola nino'", "hello boy"),
                  ("can you translate 'hola nina'?", "hello girl")]

questions_lvl3 = [("can you translate 'hola ninos'?", "hello boys"),
                  ("can you translate 'hola ninas'?", "hello girls"),
                  ("what does 'gracias ninos' mean?", "thank you boys"),
                  ("what does 'gracias ninas' mean?", "thank you girls"),
                  ("what does 'gracias nino' mean?", "thank you boy")]
questions_lvl4 = [("

questions_lvl5 = [("
points = 0
level = 0

# Level 1 loop
while points < 100:
    for q, correct in questions:
        answer = input(q + " ")
        if answer.lower() == correct.lower():
            points += 50
            print("Correct!")
        else:
            print("Incorrect. The correct answer is:", correct)
        print("Your current points:", points)
        if points >= 100:
            print(f"Congratulations! You've reached 100 points!")
            level += 1
            print("You leveled up! Current level:", level)
            print("")
            break
print("Each question you answer rewards you will 75 points and will go to 100 points! later but dont get too excited as the questions will get progressively harder and start generating you less points over time")
# Level 2 loop
while points < 250:
    for q, correct in questions_lvl2:
        answer = input(q + " ")
        if answer.lower() == correct.lower():
            points += 75
            print("Correct!")
        else:
            print("Incorrect. The correct answer is:", correct)
        print("Your current points:", points)
        if points >= 250:
            print("Congratulations! You've reached 250 points!")
            level += 1
            print("You leveled up! Current level:", level)
            break

# Level 3 loop
while points < 750:
    for q, correct in questions_lvl3:
        answer = input(q + " ")
        if answer.lower() == correct.lower():
            points += 100
            print("Correct!")
        else:
            print("Incorrect. The correct answer is:", correct)
        if points == 550:
            print("You have reached 550 points, but you need to reach 750 points to level up.")
        if points >= 750:
            print("Congratulations! You've reached 750 points!")
            level += 1
            print("You leveled up! Current level:", level)
            break

print ("you reached level 4 now the questions you complete from here are only gonna give you 50 points get to working")
#level 4 loop
while points < 1000:
    for q, correct in questions_lvl4:
        answer - input(q + " ")
        if answer.lower() == correct.lower():
            points += 50
            print("Correct!")
        else:
            print("youre traaaash kiid the answer was:", correct)
        if points == 900:
            print("youre at 900 points just two more to go until your next level")
        if points >= 1000:
            print ("Congrats onmaking it to 1000 points!!!")
            level += 1
            print("You made it to 1000 points you made it to level 4!")

#level 5 loop
while points < 1500:
    for q, correct in questions_lvl5:
        answer = input (q + " ")
        if answer.lower() == correct.lower():
            points += 50
            print("correct!")
        else:
            print("You got it wrong the answer was:", correct)
        if points == 1250:
            print("youre halfway to the next level keep going!")
        if points >= 1500:
            print("you made it to level five!")
            level += 1



