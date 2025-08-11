# A list of dictionaries to hold our quiz questions
quiz_questions = [
    {
        "question": "What is the capital of France?",
        "answer": "Paris"
    },
    {
        "question": "Which planet is known as the Red Planet?",
        "answer": "Mars"
    },
    {
        "question": "What is 2 + 2?",
        "answer": "4"
    }
]
def run_quiz():
  score=0  #initialize the score
  #loop through each dictionary in quiz_questions list
  for question_data in quiz_questions:
    #print the questions
    print(question_data["question"])
    #get user's input
    user_answer=input("your answer:")
    #we will add the consitional logic here in the next
    if user_answer.lower()==question_data["answer"].lower():
      print("Correct!")
      score+=1
    else:
      print(f"Wrong the correct answer was {question_data['answer']}.")
    print("-"*20) #prints a line for separation
  print(f"Quiz complte! your scores {score} out of {len(quiz_questions)} questions correct.")
run_quiz()