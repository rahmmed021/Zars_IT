#!/usr/bin/env bash
set -e

PUBLIC_HTML="/home/aliflfyi/public_html"
PROJECT_ROOT="$(cd "$(dirname "$0")" && pwd)"

mkdir -p "$PUBLIC_HTML/static"
mkdir -p "$PUBLIC_HTML/media"

python manage.py collectstatic --noinput

if [ -d "$PROJECT_ROOT/media" ]; then
  cp -R "$PROJECT_ROOT/media/." "$PUBLIC_HTML/media/"
fi

find "$PUBLIC_HTML/static" -type d -exec chmod 755 {} \;
find "$PUBLIC_HTML/static" -type f -exec chmod 644 {} \;
find "$PUBLIC_HTML/media" -type d -exec chmod 755 {} \;
find "$PUBLIC_HTML/media" -type f -exec chmod 644 {} \;

echo "Static and media files are ready."
