#!/usr/bin/env python3
"""Файл установки пакета survey_analysis."""
from setuptools import setup, find_packages

setup(
    name='survey_analysis',
    version='0.0.1',
    packages=find_packages(),
    scripts=["bin/survey_analysis.py"],
    author='Ушакова Валерия',
    description='Курсовой проект: Анализ опросов',
    install_requires=[],
)
