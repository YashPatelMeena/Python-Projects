Quiz =[
    {
        "question":"What is python?", 
        "options":["programming language", "software", "framework", "database"],
        "answer":1
    },{
        "question":"what's the capital of India?",
        "options":["Mumbai","Kolkata","Bengaluru","New Delhi"],
        "answer":4    
    },{
        "question":" The second person which landed on moon is?",
        "options":["Neil Armstrom","Buzz Aldrin","Sunita Willams","Dwight D.Eisenhower"],
        "answer":2
    },{
        "question":"Which team won the first Men's T20 world cup?",
        "options":["Australia","NZ","India","WI"],
        "answer":3
    },{
        "question":"Who is the richest person in the world?",
        "options":["Jeff Bezos","Elon Musk","Bill Gates","Steve Jobs"],
        "answer":2
    }
]

score = 0

for i in Quiz:
    print(i["question"])

    option_number = 1
    for j in i["options"]:
        print(option_number,".",j)
        option_number +=1
        
    user_input = int(input("enter the answers:"))

    if user_input  == i["answer"]:
       print("correct answer")
       score += 1
    else:
        print("Wrong answer")

name = input("Enter your Name:")

f1=open("file1.txt","a")
f1.write(name+ "|" +str(score))
f1.close()

