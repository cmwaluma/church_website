#!/usr/bin/env powershell
# Django command wrapper - runs commands from the church directory

$churchPath = Join-Path $PSScriptRoot "church"
Push-Location $churchPath

& python manage.py $args

Pop-Location
