"""Модуль для расчета статистики."""

class StatsCalculator:
    """Класс для подсчета результатов."""

    def __init__(self, survey_manager):
        self._survey = survey_manager

    def answer_distribution(self, question: str) -> dict:
        """
        Считает, сколько раз встретился каждый ответ на вопрос.

        :param question: Текст вопроса.
        :return: Словарь {ответ: количество}.
        """
        distribution = {}
        if question not in self._survey.questions:
            return distribution

        q_index = self._survey.questions.index(question)
        for answers in self._survey.respondents.values():
            if q_index < len(answers):
                ans = answers[q_index]
                distribution[ans] = distribution.get(ans, 0) + 1
        return distribution
