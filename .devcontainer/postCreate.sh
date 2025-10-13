#!/bin/bash

npm install
pipx install pip-tools
python -m venv venv
# shellcheck disable=SC1091
source venv/bin/activate
pip install -r requirements-dev.txt
pre-commit install --install-hooks
sudo sed -i "s/set compatible/set nocompatible/g" /etc/vim/vimrc.tiny
