#!/bin/bash
set -euo pipefail

COMMIT_SHA="${1:?Commit SHA puuttuu}"

REPO_DIR="/home/ubuntu/viikko2-python/viikko5"
APP_DIR="/opt/viikko5"

echo "Aloitetaan Week 5 deploy: $COMMIT_SHA"

rsync -a --delete \
    --exclude='venv/' \
    --exclude='.env' \
    "$REPO_DIR/" "$APP_DIR/"

chown -R viikko5:viikko5 "$APP_DIR"

sudo -u viikko5 "$APP_DIR/venv/bin/pip" install -r "$APP_DIR/requirements.txt"

install -o root -g root -m 644 \
    "$REPO_DIR/deploy/viikko5.service" \
    /etc/systemd/system/viikko5.service

install -o root -g root -m 644 \
    "$REPO_DIR/deploy/viikko5-nginx.conf" \
    /etc/nginx/snippets/viikko5.conf

printf 'GITHUB_SHA=%s\n' "$COMMIT_SHA" > /etc/viikko5-release.env
chmod 644 /etc/viikko5-release.env

systemctl daemon-reload
nginx -t
systemctl reload nginx
systemctl restart viikko5

sleep 3

curl -fsS http://127.0.0.1:8002/health

echo "Deploy onnistui!"
