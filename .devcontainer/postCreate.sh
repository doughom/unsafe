#!/bin/bash

pipx install pip-tools
python -m venv venv
source venv/bin/activate
pip install -r requirements-dev.txt
pre-commit install --install-hooks
