#!/usr/bin/env python3

import argparse
import os
import base64

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


# -----------------------------
# Derive AES-256 key from password
# -----------------------------
def derive_key(password: str, salt: bytes):
    kdf = Scrypt(
        salt=salt,
        length=32,      # AES-256
        n=2**14,
        r=8,
        p=1,
    )
    return kdf.derive(password.encode())


# -----------------------------
# Encrypt File
# -----------------------------
def encrypt_file(input_file, output_file, password):

    with open(input_file, "rb") as f:
        data = f.read()

    salt = os.urandom(16)
    nonce = os.urandom(12)

    key = derive_key(password, salt)

    aes = AESGCM(key)

    ciphertext = aes.encrypt(nonce, data, None)

    with open(output_file, "wb") as f:
        f.write(salt)
        f.write(nonce)
        f.write(ciphertext)

    print(f"[+] Encrypted -> {output_file}")


# -----------------------------
# Decrypt File
# -----------------------------
def decrypt_file(input_file, output_file, password):

    with open(input_file, "rb") as f:
        salt = f.read(16)
        nonce = f.read(12)
        ciphertext = f.read()

    key = derive_key(password, salt)

    aes = AESGCM(key)

    plaintext = aes.decrypt(nonce, ciphertext, None)

    with open(output_file, "wb") as f:
        f.write(plaintext)

    print(f"[+] Decrypted -> {output_file}")


# -----------------------------
# CLI
# -----------------------------
def main():

    parser = argparse.ArgumentParser(
        description="AES-256 Image Encryption Tool"
    )

    parser.add_argument(
        "mode",
        choices=["enc", "dec"],
        help="Encrypt or decrypt"
    )

    parser.add_argument("input")
    parser.add_argument("output")

    parser.add_argument(
        "-p",
        "--password",
        required=True,
        help="Encryption password"
    )

    args = parser.parse_args()

    try:
        if args.mode == "enc":
            encrypt_file(args.input, args.output, args.password)
        else:
            decrypt_file(args.input, args.output, args.password)

    except Exception as e:
        print("[-]", e)


if __name__ == "__main__":
    main()