import random


class Question(object):
    """
        Represents an OpenTDB question object.

        Parameters
        ----------
        - `dict` data: The internal data passed to create a new instance.
    """

    def __init__(self, data):
        self.category = data.get('category')
        self.type = data.get('type')
        self.difficulty = data.get('difficulty')
        self.question = data.get('question')
        self.correct_answer = data.get('correct_answer')
        self.incorrect_answers = data.get('incorrect_answers')
        answers = [self.correct_answer] + self.incorrect_answers
        random.shuffle(answers)
        self.answers = answers

    def __str__(self):
        return self.question

    def __repr__(self):
        return f'Question(data={{"category": {self.category.id}, "type": "{self.type}", "difficulty": "{self.difficulty}", "question": "{self.question}", "correct_answer": "{self.correct_answer}", "incorrect_answers": {self.incorrect_answers}}})'
