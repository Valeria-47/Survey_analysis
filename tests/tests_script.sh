#!/bin/bash

# Переходим в корень проекта
cd "$(dirname "$0")/.." || exit

echo ""
echo "ТЕСТ 1: Успешный опрос и сохранение в файл"

echo ""
echo -e "Иван\nPython\n20" | python -m bin.Survey_analysis --report report_ivan.txt

echo ""
echo "ТЕСТ 2: Опрос другого пользователя (вывод в консоль)"

echo ""
echo -e "Мария\nJava\n22" | python -m bin.Survey_analysis

echo ""
echo "ТЕСТ 3: Проверка ошибки (повторный ввод имени)"
echo "======================================"
# Пытаемся добавить Ивана еще раз (должна сработать ошибка)
echo -e "Иван\nC++\n19" | python -m bin.Survey_analysis || echo "Ошибка (Иван уже есть) перехвачена успешно!"

echo ""
echo "Все тесты завершены!"
