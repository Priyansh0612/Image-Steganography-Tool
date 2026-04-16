# 🛡️ SecureImage: Advanced Image Steganography

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8+-blue.svg" alt="Python Version">
  <img src="https://img.shields.io/badge/Encryption-AES%20256-red.svg" alt="Encryption">
  <img src="https://img.shields.io/badge/Integrity-HMAC--SHA256-orange.svg" alt="Integrity">
  <img src="https://img.shields.io/badge/GUI-Tkinter-brightgreen.svg" alt="GUI">
</p>

**SecureImage** is a Python-based application that securely hides encrypted messages inside images. Combining military-grade encryption with undetectable randomized Least Significant Bit (LSB) steganography, the platform ensures your secure data is kept private, tamper-proof, and easily retrievable.

---

## ✨ Features

- **Military-Grade Encryption**: Protect payloads using AES-256 in CBC mode.
- **Tamper Detection**: Incorporates HMAC-SHA256 to instantly detect corrupted or manipulated messages.
- **Undetectable Steganography**: Implements randomized LSB embedding across pixels via PRNG, making signature analysis virtually impossible.
- **Modern User Interface**: User-friendly, aesthetically pleasing Tkinter-based desktop interface.
- **Highly Modular**: Decoupled component architecture designed for flexibility and scale.

## 📂 Project Structure

```text
Image-Steganography-Tool/
├── src/
│   ├── main.py            # Application entry point and UI Controller
│   ├── gui.py             # Tkinter graphical interface
│   ├── encryption.py      # AES-256 encryption module
│   ├── decryption.py      # AES-256 decryption module
│   ├── steganography.py   # LSB embedding and extraction logic
│   └── integrity.py       # HMAC verification algorithms
├── tests/                 # Unit and integration test suites
├── requirements.txt       # Project dependencies
├── .gitignore             # Version control exclusion rules
└── README.md              # Project documentation
```

## ⚙️ Architecture & Data Flow

> [!NOTE] 
> The application uses a multi-layered security model where the ciphertext is validated entirely before any decryption begins.

1. **Encryption Phase (`encryption.py`)**: Derives a secure key from the user's password utilizing PBKDF2 with a fresh random salt. The message is padded (PKCS#7) and encrypted via AES-256-CBC.
2. **Integrity Phase (`integrity.py`)**: Attaches an HMAC-SHA256 checksum to the encrypted message to ensure zero tampering occurs post-encryption.
3. **Embedding Phase (`steganography.py`)**: Calculates random LSB indices iteratively via a seeded deterministic PRNG, completely eliminating sequential visual patterns. 
4. **Extraction Pipeline**: Reads the length header, extracts exact bytes, verifies the HMAC checksum block, and decrypts back to plaintext. 

## 🚀 Getting Started

### Prerequisites

Ensure you have Python 3.8 or higher installed on your system.

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/Priyansh0612/Image-Steganography-Tool.git
   cd Image-Steganography-Tool
   ```

2. **Set up a Virtual Environment (Recommended)**
   - Windows:
     ```bash
     python -m venv .venv
     .venv\Scripts\activate
     ```
   - macOS / Linux:
     ```bash
     python3 -m venv .venv
     source .venv/bin/activate
     ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## 💡 Usage

### Launching the Application

Start the SecureImage graphical interface:

```bash
python src/main.py
```

### 🔒 Embedding a Message

1. Formulate a strong password (this is required to recover your message in the future).
2. Enter your secret text.
3. Click **"Embed Message"**.
4. Select the target cover image (JPEG/PNG).
5. Specify the output location.
   > [!WARNING]
   > The output image **must always** be saved as a `.png` file. Compressing it as a `.jpg` will destroy the steganographic payload.

### 🔓 Extracting a Message

1. Input the exact password used during the embedding phase.
2. Click **"Extract Message"**.
3. Select the manipulated steganographic `.png` file.
4. The verified, decrypted message will be revealed on screen.

## 🛡️ Security Disclaimer

While this tool implements robust encryption protocols, it is provided "as is" without warranty. Ensure to keep your original host images isolated from public platforms, as sophisticated side-channel attacks comparing the original and steganographic images can expose modified byte areas.

---
*Transform any image into a covert encrypted vault with SecureImage.*