# Educational RSA Demo

A simple Python script demonstrating the core mathematics behind RSA public-key encryption and decryption.

> **Note:** This project is for **educational purposes only**. It uses small prime numbers (`p = 61`, `q = 53`) and encrypts characters individually without padding, making it completely insecure for real-world use.

## How It Works
1. Generates a public/private key pair using two small primes (`p`, `q`), their product (`n`), Euler's totient (`T`), a public exponent (`e`), and a modular multiplicative inverse (`d`).
2. Converts a user-provided message into ASCII values and encrypts each character using `c = m^e mod n`.
3. Decrypts the ciphertext back into text using `m = c^d mod n`.

## Usage
```bash
python rsa_demo.py
