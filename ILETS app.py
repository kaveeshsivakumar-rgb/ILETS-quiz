import tkinter as tk
import random
import time

questions = [
    {
        "question": "What does the word ~Rapid~ mean",
        "choices": [

           "slow",
           "fast",
           "weak",
           "small"

           ],

        "topic": "Vocabulary Questions",
        "correct_answer":"fast"

    },
    {
         "question": "What does the word ~Fragile~ mean",
         "choices": [
            "strong",
            "Expensive",
            "Easily broken",
            "Heavy"
            ],
         "topic": "Vocabulary Questions",
          "correct_answer":"Easily Broken",

    },
    {
        
         "question": "What does the word ~Generous~ mean",
         "choices": ["Kind and giving",
                     "Angry",
                     "Intelligent",
                     "Careless"
                     ],
         "topic": "Vocabulary Questions",
         "correct_answer":"Kind and giving"
    },
    {
        
         "question": "Choose the synonym for happiness",
         "choices": [
            "sad",
            "joyfull",
            "nervous",
            "angry"
            ],
         "topic": "synonym Questions",
         "correct_answer":"Joyfull"
    },
    {
        
         "question": "Choose the synonym for difficult",
         "choices": [
            "Hard",
            "small",
            "Quick",
            "Easy"
            ],
         "topic": "synonym Questions",
         "correct_answer":"hard"
    },
    {
        
         "question": "Choose the synonym for purchase",
         "choices": [
            "eat",
            "steal",
            "sell",
            "buy"
            ],
         "topic": "synonym Questions",
          "correct_answer":"buy"
    },
    {
        
         "question": "Which sentence is correct?",
         "choices": [
            "they was playing football",
            "they were playing football",
            "they is playing football",
            "they be playing football"
            ],
         "topic": "Grammar correction Questions",
         "correct_answer":"they were playing football"
    },
    {
        "question": "Which sentence is correct?",
         "choices": [
            "i have ate breakfast",
            "i has eaten breakfast",
            "i have eaten breakfast",
            "i eating breakfast"
            ],
         "topic": "Grammar correction Questions",
         "correct_answer":"i have eaten breakfast",
    },
    {
        
        "question": "Which sentence is correct?",
         "choices": [
            "she don't like coffee",
            "she does'nt like coffee",
            "she does'nt likes coffee",
            "she no like coffee"
            ],
         "topic": "Grammar correction Questions" ,
         "correct_answer":"she does'nt like coffee",
    },
    {
        
        "question": "she arrived ---- the airport early",
         "choices": [
            "at",
            "in",
            "on",
            "for"
            ],
         "topic": "fill in the blank questions" ,
        "correct_answer":"at"

    },
    {
        "question": "we have lived here ---- 2018",
        "choices": [
           "for",
           "since",
           "during",
           "from"
           ],
        "topic": "fill in the blank questions",
        "correct_answer": "since"

    },
    {
     
        "question": "they are interested ---- learning german",
        "choices": [
           "for",
           "in",
           "during",
           "with"
           ],
        "topic": "fill in the blank questions",
        "correct_answer": "in"
    },
]


 # for the shuffling of questions

def run_quiz(questions , time_limit = 10):
    score = 0
    total_questions = len(questions)

    random.shuffle(questions)

    for q in questions:
        print(f"\nTopic: {q['topic']}")
        print(q['question'])


        #for the choices
        for i, choice in enumerate(q['choices'],1):
            print(f"{i},{choice}")

           


        #to ask the answer
        while True:
            time_limit = 10
            start_timer = time.time()

            correct_answer = input(f"\nYour answer (1-{len(q['choices'])}): ")
           
           #the timer
            if time.time() - start_timer > time_limit:
                print("time's up!")
                break 

            #to validate input
            if correct_answer.isdigit() and 1 <= int(correct_answer) <= len(q['choices']):
                selected_choice = q['choices'][int(correct_answer)-1]
                
                if selected_choice == q['correct_answer']:
                    print("correct")
                    score = score + 1
                else:
                    print(f"sorry, the correct answer is : {q['correct_answer']}")

                print(f"time taken: {time.time() - start_timer:.2f}seconds")
                break
            else:
                print("invalid input, enter a valid number")
                 

    #final marks
    print(f"\nquiz complete , your score :{score}/{total_questions}")
run_quiz(questions)
                    