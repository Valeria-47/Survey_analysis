"""Модуль для хранения вопросов и ответов."""

class SurveyManager:
    """Класс для управления опросом."""

    def __init__(self, title: str, questions: tuple = None):
        """
        :param title: Название опроса.
        :param questions: Кортеж вопросов.
        """
        self._title = title
        self._questions = list(questions) if questions else []
        self._respondents = {}  # {имя: [ответы]}

    def add_respondent(self, name: str) -> bool:
        """
        Регистрирует нового человека.

        :return: True, если добавлен, False - если уже есть.
        """
        if name in self._respondents:
            return False
        self._respondents[name] = []
        return True

    def record_answers(self, name: str, answers: list) -> None:
        """
        Записывает ответы человека.

        :raises ValueError: Если человек не найден или ответов не хватает.
        """
        if name not in self._respondents:
            raise ValueError(f"Респондент '{name}' не найден.")
        if len(answers) != len(self._questions):
            raise ValueError("Количество ответов не совпадает.")
        self._respondents[name] = list(answers)

    @property
    def title(self) -> str:
        return self._title

    @property
    def questions(self) -> list:
        return list(self._questions)

    @property
    def respondents(self) -> dict:
        return self._respondents
