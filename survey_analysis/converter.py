#!/usr/bin/env python3
"""Модуль для расчета статистики."""

class StatsCalculator:
    """Класс для подсчета результатов."""

    def __init__(self, survey_manager):
        """
        Инициализация калькулятора.

        :param survey_manager: Объект SurveyManager с данными опроса.
        """
        self._survey = survey_manager

    def answer_distribution(self, question: str) -> dict:
        """
        Считает распределение ответов на конкретный вопрос.

        :param question: Текст вопроса.
        :return: Словарь вида {"ответ": количество}.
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

if __name__ == '__main__':
    pass
