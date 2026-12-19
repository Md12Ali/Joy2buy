#!/usr/bin/env bash
# Render build script: runs on every deploy (see render.yaml).
set -o errexit

pip install -r requirements.txt
python manage.py collectstatic --noinput
python manage.py migrate --noinput

# Optional first-run helpers, controlled by environment variables.
if [ "${SEED_STORE:-false}" = "true" ]; then
    python manage.py seed_store          # safe to re-run
fi

if [ -n "${DJANGO_SUPERUSER_USERNAME:-}" ] && [ -n "${DJANGO_SUPERUSER_PASSWORD:-}" ]; then
    # Creates the staff account once; if it already exists, carry on.
    python manage.py createsuperuser --noinput || echo "Superuser already exists, skipping."
    # Apply a password changed in Render's settings to the existing account.
    python manage.py sync_superuser_password
fi
