score = 0

print("===== ONLINE QUIZ SYSTEM =====")
print("Answer the following questions:\n")

# Question 1
print("1. Which language is used for Android Development?")
print("a) Python")
print("b) Java")
print("c) C")
print("d) HTML")
ans1 = input("Your answer: ")

if ans1.lower() == 'b':
    score += 1

# Question 2
print("\n2. What does CPU stand for?")
print("a) Central Processing Unit")
print("b) Computer Processing Unit")
print("c) Central Program Unit")
print("d) Control Processing Unit")
ans2 = input("Your answer: ")

if ans2.lower() == 'a':
    score += 1

# Question 3
print("\n3. Which data structure uses FIFO?")
print("a) Stack")
print("b) Queue")
print("c) Tree")
print("d) Graph")
ans3 = input("Your answer: ")

if ans3.lower() == 'b':
    score += 1

# Question 4
print("\n4. Which company developed Python?")
print("a) Microsoft")
print("b) Google")
print("c) Python Software Foundation")
print("d) Apple")
ans4 = input("Your answer: ")

if ans4.lower() == 'c':
    score += 1

# Question 5
print("\n5. Which symbol is used for comments in Python?")
print("a) //")
print("b) <!-- -->")
print("c) #")
print("d) /* */")
ans5 = input("Your answer: ")

if ans5.lower() == 'c':
    score += 1

# Final Result
print("\n===== QUIZ RESULT =====")
print("Your Score:", score, "/5")

if score == 5:
    print("Excellent!")
elif score >= 3:
    print("Good Job!")
else:
    print("Keep Practicing!")