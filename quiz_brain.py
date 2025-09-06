"""Create a QuizBrain class, it will have two attributes: question_number = 0, which question user is on, go through question_list.
Then we will have a method next_question() - pull up question from the list depending on which question we are on.
We are passing question_bank to question_list when we initialize the quiz brain. Write an __init__() method.
Initialize the question_number to 0. Initialize the question_list to an input"""

class QuizBrain:
    def __init__(self, question_list):
        self.question_number = 0 # default
        self.question_list = question_list # comes from input
        self.score = 0


# Retrieve the item at the current question_number from the question_list.
# Use the input() function to show the user the Question text and ask for the user's answer
# Create another method still_has_questions() to ensure user keeps getting asked more questions, returns a Boolean
# Add attribute score with a default value of 0, increments after each correct answer
# Add a method check_answer() to validate user's answer

    def still_has_questions(self):
        # Returns True if there are more questions left
        return self.question_number < len(self.question_list)

    def next_question(self):
        # Get the current question
        current_question = self.question_list[self.question_number]
        # Increment the question number so it moves to the next one next time
        self.question_number += 1
        # Show the question text
        user_answer = input(f"Q{self.question_number}: {current_question.question} (True/False)?: ")
        self.check_answer(user_answer, current_question.correct_answer)

    def check_answer(self, user_answer, correct_answer):
        if user_answer.lower() == correct_answer.lower():
            print("You got it right!")
            self.score += 1
        else:
            print("Thats incorrect.")
        print(f"The Correct Answer was: {correct_answer}.")
        print(f"Your current score is {self.score} / {self.question_number} ")
        print("\n")

