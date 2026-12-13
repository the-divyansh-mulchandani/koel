#!/bin/bash

# Generate ad-hoc self-signed SSL certificate and key for HTTPS/TLS
cd "$(dirname "$0")"

CERT_DIR="certs"
mkdir -p $CERT_DIR

echo "Generating self-signed SSL certificate..."

openssl req -x509 -nodes -days 365 -newkey rsa:2048 \
    -keyout $CERT_DIR/key.pem \
    -out $CERT_DIR/cert.pem \
    -subj "/C=US/ST=State/L=City/O=Koel/CN=localhost"

echo "SSL certificate generated successfully!"
echo "Certificate: $CERT_DIR/cert.pem"
echo "Private Key: $CERT_DIR/key.pem"
