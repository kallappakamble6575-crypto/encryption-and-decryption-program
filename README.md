# Caesar Cipher Tool

A simple **Python-based Caesar Cipher tool** that allows users to encrypt and decrypt messages using a fixed shift key of 3.

This project was developed as part of my Cybersecurity Industrial Training Project 2 – Basic Encryption & Decryption.

## Features

- Encrypt text using the Caesar Cipher algorithm.
- Decrypt encrypted messages.
- Supports both uppercase and lowercase letters.
- Preserves spaces, numbers, and special characters.
- Interactive terminal menu:
  - Encrypt a message
  - Decrypt a message
  - Exit the program
- Uses Python's built-in `ord()`, `chr()`, and modulo (`%`) operations.

## Technologies Used

- **Language:** Python 3
- **Interface:** Command Line / Terminal
- **Algorithm:** Caesar Cipher

## How It Works

The Caesar Cipher is a substitution encryption technique in which each letter is shifted by a fixed number of positions in the alphabet.

This project uses a shift key of **3**.

**Example:**

| Original | Encrypted |
|---|---|
| A | D |
| B | E |
| C | F |
| H | K |

The same process is reversed during decryption.

## How to Run

1. Clone this repository:

   ```bash
   git clone https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
   ```

2. Open the project folder:

   ```bash
   cd YOUR-REPOSITORY
   ```

3. Run the Python program:

   ```bash
   python caesar_cipher.py
   ```

No external Python libraries are required.

## Example Usage

```text
================================
       CAESAR CIPHER TOOL
================================
1. Encrypt a message
2. Decrypt a message
3. Exit

Enter user choice: 1

Enter a string: Hello World

Encrypted value:
Khoor Zruog
```

## Concepts Learned

Through this project, I practised:

- Python conditional statements (`if`, `elif`, `else`)
- `for` loops
- String handling
- ASCII values using `ord()` and `chr()`
- Modulo arithmetic
- Basic encryption and decryption logic
- Building a menu-driven terminal application

## Disclaimer

The Caesar Cipher is a basic educational encryption technique. It is not suitable for protecting sensitive information or real-world secure communication.

## Author

**Kaushal Kamble**

GitHub: [@kallappakamble6575-crypto](https://github.com/kallappakamble6575-crypto)

---

*Built as a beginner Python and cybersecurity learning project.*