#!/usr/bin/env python3
"""Скрипт запуска утилиты опросов."""

import argparse
from Survey_analysis_pkg import SurveyManager, ReportBuilder, DEFAULT_QUESTIONS

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description="Утилита опросов")
    parser.add_argument('--report', help="Файл для сохранения отчета")
    args = parser.parse_args()

    survey = SurveyManager("Курсовой опрос", DEFAULT_QUESTIONS)

    while True:
        print("\nДобавление нового респондента")
        name = input("Введите ваше имя (или Enter, чтобы завершить):\n")

        if name.lower() == '':
            break

        if not survey.add_respondent(name):
            print(f"Ошибка: {name} уже есть.")
            continue
        answers = []
        print(f"\nОпрос для {name}:")
        for q in survey.questions:
            answers.append(input(f"{q} "))

        try:
            survey.record_answers(name, answers)
            print(f"Ответы {name} успешно сохранены!")
        except ValueError as e:
            print(f"Ошибка: {e}")

    print("\nФормирование отчета...")
    builder = ReportBuilder(survey)
    report = builder.build()

    if args.report:
        with open(args.report, 'w', encoding='utf-8') as f:
            f.write(report)
        print(f"Отчет сохранен в {args.report}")
    else:
        print("\n" + report)
