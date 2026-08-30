@echo off
REM Django command wrapper for Windows
CD /D "%~dp0church"
python manage.py %*
