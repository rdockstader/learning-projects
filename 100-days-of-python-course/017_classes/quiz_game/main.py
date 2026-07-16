from question_model import Question
from quiz_brain import QuizBrain
from data import question_data

question_bank = []
for info in question_data:
    question_bank.append(Question(info["text"], info["answer"]))

brain = QuizBrain(question_bank)

while brain.still_has_questions():
    brain.next_question()

print(f"You've completed the quiz! your score was {brain.score}/{brain.question_number}")