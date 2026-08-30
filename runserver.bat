@echo off
cd "%~dp0church"
python manage.py runserver %*
