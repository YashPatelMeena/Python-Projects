Quiz = []
for k in range(2):
    q={}
    question=input("Enter question:")
    o=[]
    for i in range(4):
        o.append(input("Enter option:"))
    ans=input("Enter correct answer:")
   
    q.update({
        "question":question, 
        "options":o, 
        "answer":ans
        })
    
    Quiz.append(q)
print(Quiz)

score = 0
for j in Quiz:
    print(j["question"])

    option_number = 1
    for m in j["options"]:
        print(option_number,".",m)
        option_number +=1

    user_input = input("Enter correct answer:")

    if user_input == j["answer"]:
        print("correct answer.")
        score+=1
    else:
        print("Wrong answer.")

print("Total Score = ",score)
