questions = [("What do you think 'hola' means?", "hello"),
             ("What does 'gracias' mean?", "thank you")]

questions_lvl2 = [("translate this word 'hola nino'", "hello boy"),
                  ("can you translate 'hola nina'?", "hello girl")]

questions_lvl3 = [("can you translate 'hola ninos'?", "hello boys"),
                  ("can you translate 'hola ninas'?", "hello girls"),
                  ("what does 'gracias ninos' mean?", "thank you boys"),
                  ("what does 'gracias ninas' mean?", "thank you girls"),
                  ("what does 'gracias nino' mean?", "thank you boy")]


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

