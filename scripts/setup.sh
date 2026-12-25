#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")/.."
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --disable-pip-version-check --no-cache-dir -r requirements.txt
python -m pip check
if [ ! -e .dev-key ]; then
    (umask 077 && set -C && python -c 'import secrets; print(secrets.token_urlsafe(48))' > .dev-key)
fi
python manage.py migrate --noinput
python manage.py check
