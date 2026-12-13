#!/bin/bash

echo ""
echo "ТЕСТ 1: Успешный опрос (сохранение в файл)"
echo ""
echo -e "Иван\nPython\n20\n" | python bin/survey_analysis.py --report report_ivan.txt

echo ""
echo "ТЕСТ 2: Опрос другого пользователя (вывод в консоль)"
echo ""
echo -e "Мария\nJava\n22\n" | python bin/survey_analysis.py

echo ""
echo "ТЕСТ 3: Проверка ошибки (повторный ввод имени)"
echo ""
echo -e "Иван\nC++\n19\n" | python bin/survey_analysis.py || echo "Ошибка (Иван уже есть) перехвачена успешно!"
