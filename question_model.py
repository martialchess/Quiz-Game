class Question:
    """Models each Question"""
    def __init__(self, q_text, q_answer):
        self.question = q_text
        self.correct_answer = q_answer


# new_q = Question("question", "False")
# print(new_q.text)