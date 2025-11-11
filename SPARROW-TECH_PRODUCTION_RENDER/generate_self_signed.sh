#!/bin/bash
set -e
DIR="$(cd "$(dirname "$0")" && pwd)"
OUT="$DIR/nginx/certs"
mkdir -p "$OUT"
openssl req -x509 -nodes -days 365 -newkey rsa:2048 -keyout "$OUT/privkey.pem" -out "$OUT/fullchain.pem" -subj "/C=US/ST=State/L=City/O=SparrowTech/OU=IT/CN=localhost"
echo "Self-signed certs created in $OUT"
