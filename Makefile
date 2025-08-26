# Makefile — Django helpers (Ubuntu/Linux)
# Usage examples:
#   make venv            # create virtualenv in ./venv
#   make install         # pip install -r requirements.txt
#   make makemigrations  # or: make makemigrations app=loja
#   make migrate
#   make runserver       # default 0.0.0.0:8000
#   make up              # makemigrations + migrate + runserver
#
# Optional: place environment vars in a .env file (KEY=VALUE per line).
# They will be exported automatically for each command.

SHELL := /usr/bin/env bash
.DEFAULT_GOAL := help

# ---- Config ----
VENV ?= venv
PY   := $(VENV)/bin/python
PIP  := $(VENV)/bin/pip
MANAGE := manage.py
ENV_FILE ?= .env

HOST ?= 0.0.0.0
PORT ?= 8000

.PHONY: help venv install makemigrations migrate runserver up superuser freeze shell collectstatic clean

help:
\t@echo "Django Makefile — comandos disponíveis:"
\t@echo "  make venv            -> cria virtualenv em ./$(VENV)"
\t@echo "  make install         -> instala requirements.txt"
\t@echo "  make makemigrations  -> cria migrações (use app=<nome>)"
\t@echo "  make migrate         -> aplica migrações"
\t@echo "  make runserver       -> inicia o servidor em $(HOST):$(PORT)"
\t@echo "  make up              -> makemigrations + migrate + runserver"
\t@echo "  make superuser       -> cria superusuário"
\t@echo "  make freeze          -> atualiza requirements.txt"
\t@echo "  make shell           -> abre o shell do Django"
\t@echo "  make collectstatic   -> coleta arquivos estáticos"
\t@echo "  make clean           -> remove __pycache__ e *.pyc"

# Cria o virtualenv se não existir
venv:
\ttest -d $(VENV) || python3 -m venv $(VENV)
\t@echo "Virtualenv pronto em $(VENV)/"

# Instala dependências
install: venv
\t$(PIP) install --upgrade pip
\t@if [ -f requirements.txt ]; then \\\n\t\t$(PIP) install -r requirements.txt; \\\n\telse \\\n\t\techo "requirements.txt não encontrado, ignorando..."; \\\n\tfi

# Helper para exportar .env se existir
define export_env
set -a; [ -f $(ENV_FILE) ] && source $(ENV_FILE); set +a;
endef

makemigrations: venv
\t@{ $(export_env) . $(VENV)/bin/activate && $(PY) $(MANAGE) makemigrations $(app); }

migrate: venv
\t@{ $(export_env) . $(VENV)/bin/activate && $(PY) $(MANAGE) migrate; }

runserver: venv
\t@{ $(export_env) . $(VENV)/bin/activate && $(PY) $(MANAGE) runserver $(HOST):$(PORT); }

# Executa tudo na ordem: makemigrations -> migrate -> runserver
up: makemigrations migrate runserver

superuser: venv
\t@{ $(export_env) . $(VENV)/bin/activate && $(PY) $(MANAGE) createsuperuser; }

freeze: venv
\t@{ $(export_env) . $(VENV)/bin/activate && $(PIP) freeze > requirements.txt; }

shell: venv
\t@{ $(export_env) . $(VENV)/bin/activate && $(PY) $(MANAGE) shell; }

collectstatic: venv
\t@{ $(export_env) . $(VENV)/bin/activate && $(PY) $(MANAGE) collectstatic --noinput; }

clean:
\tfind . -name '__pycache__' -type d -exec rm -rf {} +; \\\n\tfind . -name '*.pyc' -delete
