 # QUIZ GAME in PYTHON:

    #Questions,Options and Answers:
quiz={
        "1.which planet is known as the RED Planet?":{
            "options":["a.Earth","b.Mars","c.Venus","d.Jupiter"],"answer":"b"
            },
        "2.If you throw a red stone into the blue sea,what will it become?":{
            "options":["a.Wet","b.Red Fish","c.Floating Stone","d.Invisible"],"answer":"a"
            },
        "3.What can travel around the world while staying in the corner?":{
            "options":["a.Stamp","b.Sunlight","c.WiFi","d.Globe"],"answer":"a"
            },
        "4.The more you take away from me, the bigger i get.What am I?":{
            "options":["a.A hole","b.Shadow","c.Balloon","d.Mystery"],"answer":"a"
            },
        "5.Which programming language is known as mother of all languages?":{
            "options":["a.Python","b.C","c.Java","d.Assembly"],"answer":"b"
            }
        }
score = 0
print("🎊Welcome to the Quiz Game🎉")
print("*" * 50)

#Loop for question
for q, data in quiz.items():
    print("\n" +q)
    for option in data["options"]:
        print(option)
    answer = input("Enter your answer(a/b/c/d):").lower()
    if answer==data["answer"]:
        print("✅ Correct!")
        score +=1
    else:
            print("❌ Wrong! The correct answer is:",data["answer"])
print("\n🍬 Your final score is:",score,"/",len(quiz))
if score == len(quiz):
    print("🏆 Excellent! You played awsome!!")
elif score>=len (quiz)//2:
    print("👍 Good job!!")
else:
    print("👏🏻 Better luck next time!!")
            
    
        
        
