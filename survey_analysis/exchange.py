#!/usr/bin/env python3
"""Модуль для формирования отчета."""

from .converter import StatsCalculator

class ReportBuilder:
    """Класс для создания текстового отчета."""

    def __init__(self, survey_manager):
        """
        Инициализация строителя отчетов.

        :param survey_manager: Объект SurveyManager.
        """
        self._survey = survey_manager
        self._calculator = StatsCalculator(survey_manager)

    def build(self) -> str:
        """
        Формирует текстовый отчет по опросу.

        :return: Строка с готовым отчетом.
        """
        lines = [
            f"ОПРОС: {self._survey.title}",
            f"Всего респондентов: {len(self._survey.respondents)}",
            "---"
        ]
        for q in self._survey.questions:
            lines.append(f"Вопрос: {q}")
            dist = self._calculator.answer_distribution(q)
            for ans, count in dist.items():
                lines.append(f"  - {ans}: {count} чел.")
            lines.append("")
        return "\n".join(lines)

if __name__ == '__main__':
    pass
