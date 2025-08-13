# SecureImage: Advanced Steganography Tool

A Python application that securely hides encrypted messages inside images using AES-256 encryption and verifies integrity with HMAC-SHA256.

## Features
- **Military-Grade Encryption**: AES-256 in CBC mode
- **Tamper Detection**: HMAC-SHA256 verification
- **Secure Embedding**: Randomized LSB steganography with PRNG
- **Modern GUI**: Intuitive Tkinter interface
- **Modular Design**: Separate components for encryption/decryption

## Requirements
- Python 3.8 or higher
- The required Python packages are listed in `requirements.txt`

## Installation

1. Clone or download this repository
2. Create a virtual environment (recommended):
```bash
python -m venv .venv
```

3. Activate the virtual environment:
   - On Windows:
   ```bash
   .venv\Scripts\activate
   ```
   - On macOS/Linux:
   ```bash
   source .venv/bin/activate
   ```

4. Install the required packages:
```bash
pip install -r requirements.txt
```

## Running the Application

1. Make sure your virtual environment is activated
2. Run the application:
```bash
python main.py
```

## How to Use

### Embedding a Message:
1. Enter your password (remember this for extraction)
2. Type the message you want to hide
3. Click "Embed Message"
4. Select an image file to hide the message in
5. Choose where to save the output image (must be PNG)

### Extracting a Message:
1. Enter the same password used for embedding
2. Click "Extract Message"
3. Select the image containing the hidden message
4. The extracted message will be displayed if successful

## Important Notes
- Always save the output image as PNG to prevent data loss
- Remember your password - it cannot be recovered if lost
- The maximum message size depends on the image dimensions
- Modifying the image after embedding will corrupt the hidden message

## Troubleshooting
- If extraction fails, verify you're using the correct password
- Make sure you're using the unmodified stego image
- Check that all dependencies are installed correctly
- Ensure you're using a supported Python version

# Project Structure and Flow

## File Structure

```
project/
├── main.py            # Entry point
├── gui.py             # Tkinter interface
├── encryption.py      # AES-256 encryption
├── decryption.py      # AES-256 decryption
├── steganography.py   # Data embedding/extraction
├── integrity.py       # HMAC generation/verification
```

## Component Architecture

### 1. main.py
- **Purpose**: Application entry point and GUI controller
- **Key Functions**:
  - `ModernSteganographyApp`: Main application class
  - `create_main_content()`: Renders home screen
  - `show_encrypt_page()`/`show_decrypt_page()`: Page navigation
  - `encrypt_data()`: Orchestrates full encryption flow
  - `decrypt_message()`: Orchestrates full decryption flow
- **Dependencies**: `tkinter`, `PIL.Image`, all other components

### 2. encryption.py
- **Purpose**: Secure message encryption
- **Key Functions**:
  - `Encryption.__init__()`: Generates salt and derives key using PBKDF2
  - `Encryption.encrypt()`: 
    - AES-256 CBC mode with random IV
    - PKCS#7 padding
    - Returns base64-encoded (IV + ciphertext)
- **Security**:
  - 16-byte random salt
  - 1,000,000 PBKDF2 iterations
  - 16-byte random IV per encryption

### 3. decryption.py
- **Purpose**: Secure message decryption
- **Key Functions**:
  - `Decryption.__init__()`: Recreates key from password+salt
  - `Decryption.decrypt()`:
    - Extracts IV from ciphertext
    - AES-256 CBC decryption
    - PKCS#7 unpadding
- **Security**:
  - Salt must match encryption phase
  - Automatic IV extraction

### 4. steganography.py
- **Purpose**: Secure data embedding/extraction
- **Key Functions**:
  - `Steganography.embed_data()`:
    - Encodes data length in first 32 pixels
    - Randomizes LSB embedding using SHA-256 seeded PRNG
  - `Steganography.extract_data()`:
    - Reads length header
    - Reconstructs data using same PRNG sequence
- **Capacity**: 
  - Theoretical: `width × height × 3` bits
  - Practical: 1MB safety limit
- **Security**:
  - Seed-derived permutation prevents pattern analysis

### 5. integrity.py
- **Purpose**: Tamper detection
- **Key Functions**:
  - `Integrity.generate_hmac()`: Creates SHA-256 HMAC
  - `Integrity.verify_hmac()`: Constant-time comparison
- **Security**:
  - 16-byte random HMAC key
  - SHA-256 cryptographic hashing
  - HMAC prevents bit-flipping attacks

### Component Interaction
```
   - GUI->>Encryption: encrypt(message)
   -Encryption->>Integrity: generate_hmac(ciphertext)
   -Integrity->>Steganography: embed(salt+key+ciphertext+hmac)
   -Steganography->>GUI: save_image()
   -GUI->>Steganography: extract()
   -Steganography->>Integrity: verify_hmac()
   -Integrity->>Decryption: decrypt(verified_data)
   -Decryption->>GUI: show(message)
``` 

## Data Flow

### Embedding Process:
1. **User Input** (main.py)
   - User enters message and password
   - Selects cover image

2. **Encryption** (encryption.py)
   - Message is encrypted using AES-256
   - Password is used for key generation

3. **Integrity** (integrity.py)
   - Hash is generated for encrypted message
   - Hash is appended to encrypted data

4. **Steganography** (steganography.py)
   - Combined data is embedded in image
   - Modified image is saved

### Extraction Process:
1. **User Input** (main.py)
   - User enters password
   - Selects stego image

2. **Steganography** (steganography.py)
   - Hidden data is extracted from image
   - Data is split into message and hash

3. **Integrity** (integrity.py)
   - Hash is verified
   - Ensures message hasn't been tampered

4. **Decryption** (decryption.py)
   - Message is decrypted using password
   - Original message is displayed

## Security Features
- AES-256 encryption for message confidentiality
- LSB steganography for covert communication
- SHA-256 hashing for integrity verification
- Password-based access control
- Capacity validation
- Error handling

## Error Handling
- Invalid password detection
- Image capacity validation
- File format validation
- Integrity check failures
- Corruption detection

## User Interface
- Password input field
- Message input field
- Embed/Extract buttons
- File selection dialogs
- Status updates
- Error messages

This structure ensures:
1. Modular design
2. Clear separation of concerns
3. Secure data handling
4. User-friendly interface
5. Robust error handling 