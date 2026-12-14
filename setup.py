#!/usr/bin/env python3
"""Файл установки пакета survey_analysis."""
from setuptools import setup, find_packages

setup(
    name='survey_analysis',
    version='0.0.2',
    packages=find_packages('.'),
    scripts=["bin/survey_analysis.py"],
    url='https://github.com/Valeria-47/survey_analysis.git',
    license='Apache-2.0',
    author='Ушакова Валерия',
    description='Курсовой проект: Анализ опросов',
    include_package_data=True,
    install_requires=[],
)
