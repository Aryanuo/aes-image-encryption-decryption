# 🔐 AES Image Encryption Tool

A secure command-line utility for encrypting and decrypting image files using **AES-256-GCM**, one of the most widely trusted symmetric encryption algorithms. The tool derives a 256-bit encryption key from a user-supplied password using the **Scrypt** key derivation function, ensuring strong protection against brute-force attacks.

Unlike simple pixel manipulation techniques, this application encrypts the **entire file**, making the encrypted output indistinguishable from random data while preserving the original file after successful decryption.

> **Note:** Although designed with image files in mind, this tool can encrypt and decrypt **any type of file** because it operates on raw bytes.

---

# ✨ Features

* 🔒 AES-256-GCM authenticated encryption
* 🔑 Password-based key derivation using Scrypt
* 🎲 Random salt generated for every encryption
* 🔄 Random nonce (IV) for each encrypted file
* 🛡️ Built-in integrity verification
* ⚡ Fast and lightweight command-line interface
* 💻 Cross-platform (Windows, Linux, macOS)
* 📁 Works with any file type

---

# 🛠 Technologies Used

* Python 3.8+
* Cryptography Library
* AES-256-GCM
* Scrypt Key Derivation Function (KDF)

---

# 📂 Project Structure

```
.
├── imgcrypt.py
└── README.md
```

---

# 📦 Installation

Clone the repository:

```bash
git clone https://github.com/Aryanuo/aes-image-encryption-decryption.git

cd aes-image-encryption-decryption
```

Install the required dependency:

```bash
pip install cryptography
```

---

# 🚀 Usage

```
python3 imgcrypt <mode> <input> <output> -p <password>
```

## Arguments

| Argument | Description         |
| -------- | ------------------- |
| `mode`   | `enc` or `dec`      |
| `input`  | Input file          |
| `output` | Output file         |
| `-p`     | Encryption password |

---

# 🔐 Encrypt an Image

```bash
python3 imgcrypt enc image.jpg encrypted.img -p "MyStrongPassword123!"
```

Example Output

```
[+] Encrypted -> encrypted.img
```

The output file contains encrypted binary data and cannot be opened until decrypted with the correct password.

---

# 🔓 Decrypt an Image

```bash
python aes_image.py dec encrypted.img recovered.jpg -p "MyStrongPassword123!"
```

Example Output

```
[+] Decrypted -> recovered.jpg
```

The recovered image will be identical to the original if the correct password is provided.

---

# 📖 How It Works

## Encryption

1. Read the input file as raw bytes.
2. Generate a random 16-byte salt.
3. Generate a random 12-byte nonce.
4. Derive a 256-bit key from the password using Scrypt.
5. Encrypt the data using AES-256-GCM.
6. Store:

```
+-----------+-----------+----------------------+
| Salt      | Nonce     | Encrypted Data       |
+-----------+-----------+----------------------+
```

---

## Decryption

1. Read the salt and nonce from the encrypted file.
2. Derive the same AES key using the supplied password.
3. Decrypt the ciphertext.
4. Verify authentication automatically.
5. Restore the original file.

---

# 🔒 Security Features

* AES-256-GCM authenticated encryption
* 256-bit encryption keys
* Password hashing with Scrypt
* Random salt for every encryption
* Random nonce for every encryption
* Protection against tampering
* Strong resistance to brute-force attacks (with a strong password)

---

# ⚠️ Important Notes

* The **same password** must be used for encryption and decryption.
* If the password is incorrect, decryption will fail.
* Each encryption generates a unique salt and nonce, meaning encrypting the same file twice produces different ciphertext.
* Do not lose your password—encrypted files cannot be recovered without it.

---

# 📷 Example

```
image.jpg
     │
     ▼
Encrypt
     │
     ▼
encrypted.img
     │
     ▼
Decrypt
     │
     ▼
recovered.jpg
```

---

# 📌 Requirements

* Python 3.8 or later
* cryptography

---

# 🚧 Future Improvements

* Graphical User Interface (GUI)
* Batch encryption/decryption
* Folder encryption
* Progress bar for large files
* Drag-and-drop support
* File compression before encryption
* Secure password prompt (without displaying input)
* Optional key file authentication

---

# 📜 License

This project is licensed under the **MIT License**.

---

# 👨‍💻 Author

**Aryan Verma**

Feel free to fork the project, submit issues, or contribute improvements.
