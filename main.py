from question_model import Question
from data import question_data
from quiz_brain import QuizBrain

question_bank = []
for question in question_data:
    question_text = question["question"]
    question_answer = question["correct_answer"]
    new_question = Question(q_text=question_text, q_answer=question_answer) # Can remove q_text & q_answer to make it positional paramaters
    # This creates the Question object and we store it in new_question variable
    question_bank.append(new_question)

# Passing question_bank into question_list to be transformed
quiz = QuizBrain(question_bank)

# Create a while loop to see if quiz still has questions remaining
# While Loop: Start -> next_question() -> User types answer -> still_has_questions ? -> True -> next_question
# False -> END

while quiz.still_has_questions():
    # Ask first question
    quiz.next_question()
print("You've completed the quiz! Congraturlations! 🎉")
print(f"Your final score was: {quiz.score}/{quiz.question_number} ")

    # Alternative {len(question_bank)}