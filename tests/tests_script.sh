#!/bin/bash

echo "ТЕСТ 1: Успешный опрос (сохранение в файл)"
echo -e "Иван\nPython\n20\n" | survey_analysis --report report_ivan.txt

echo "ТЕСТ 2: Опрос другого пользователя (вывод в консоль)"
echo -e "Мария\nJava\n22\n" | survey_analysis

echo "ТЕСТ 3: Проверка ошибки (повторный ввод имени)"
echo -e "Иван\nC++\n19\n" | survey_analysis || echo "Ошибка (Иван уже есть) перехвачена успешно!"
