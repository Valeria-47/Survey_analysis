#!/usr/bin/env python3
"""Файл установки пакета Survey_analysis."""
from setuptools import setup, find_packages

setup(
    name='Survey_analysis',
    version='0.0.1',
    packages=find_packages(),
    scripts=["bin/Survey_analysis.py"],
    author='Ушакова Валерия',
    description='Курсовой проект: Анализ опросов',
    install_requires=[],
)
