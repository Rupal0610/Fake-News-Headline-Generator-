import random
from datetime import datetime

subjects = ["Akshay Kumar","Virat Kohli","Narendra Modi","Priyanka Chopra","MS Dhoni" ,"A group of cows"]
           
actions =  ["inaugrates" , "retires" , "launched" , "dances with" , "declares", "celebrates","ran"]

objects = ["at red fort", "new currency","during T20 and ODI","her birthday","to the USA","at road"]

count=1
while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    object = random.choice(objects)
    
    now = datetime.now()
    
    headline = f"BREAKING NEWS : {subject} {action} {object}"
    print("\n" + headline)

    with open("headlines.txt","a") as file:   
     file.write(f"\nHeadline {count}\n")
     file.write(f"Date : {now.strftime('%d-%m-%y')}\n")
     file.write(f"Time : {now.strftime('%H-%M-%S')}\n")
     file.write(headline + "\n")
         
    count += 1

    user_input = input("\nDo you want another headline? (yes/no)").strip().lower() #removes extra space
    if user_input == "no":
       print("\nThanks for using the Fake News Headline Generator")
       break
    
    
     
