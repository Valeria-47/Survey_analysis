#!/bin/bash

echo "ТЕСТ 1: Успешный опрос (сохранение в файл)"
echo -e "Иван\nPython\n20\n" | survey_analysis.py --report report_ivan.txt

echo "ТЕСТ 2: Опрос другого пользователя (вывод в консоль)"
echo -e "Мария\nJava\n22\n" | survey_analysis.py

echo "ТЕСТ 3: Проверка ошибки (повторный ввод имени)"
echo -e "Иван\nC++\n19\n" | survey_analysis.py || echo "Ошибка (Иван уже есть) перехвачена успешно!"
