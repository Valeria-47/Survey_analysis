#!/usr/bin/env python3
"""Модуль для хранения вопросов и ответов."""

class SurveyManager:
    """Класс для управления опросом."""

    def __init__(self, title: str, questions: tuple = None):
        """
        Инициализация опроса.

        :param title: Название опроса.
        :param questions: Кортеж с вопросами.
        """
        self._title = title
        self._questions = list(questions) if questions else []
        self._respondents = {}

    def add_respondent(self, name: str) -> bool:
        """
        Добавляет нового респондента.

        :param name: Имя респондента.
        :return: True, если добавлен, False - если уже существует.
        """
        if name in self._respondents:
            return False
        self._respondents[name] = []
        return True

    def record_answers(self, name: str, answers: list) -> None:
        """
        Записывает ответы респондента.

        :param name: Имя респондента.
        :param answers: Список ответов.
        :raises ValueError: Если респондент не найден или не совпадает число ответов.
        """
        if name not in self._respondents:
            raise ValueError(f"Респондент '{name}' не найден.")
        if len(answers) != len(self._questions):
            raise ValueError("Количество ответов не совпадает.")
        self._respondents[name] = list(answers)

    @property
    def title(self) -> str:
        """Возвращает название опроса."""
        return self._title

    @property
    def questions(self) -> list:
        """Возвращает список вопросов."""
        return list(self._questions)

    @property
    def respondents(self) -> dict:
        """Возвращает словарь с ответами респондентов."""
        return self._respondents

if __name__ == '__main__':
    pass
