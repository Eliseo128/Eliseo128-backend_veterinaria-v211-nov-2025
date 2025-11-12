#!/bin/sh
source .venv/bin/activate
python backend_veterinaria/manage.py runserver $PORT
