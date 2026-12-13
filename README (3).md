# 🔐 password-generator

A command-line Random Password Generator that creates secure passwords following the NIST 2024 guidelines.

## Description

password-generator is a small terminal application. When you run it, you choose a password length, decide whether to include symbols, and get a randomly generated password along with its strength in bits.

- **Choose a length** between 15 and 64 characters
- **Include symbols** if you want a larger character pool
- **See the entropy** (strength) of the password it generates

It's a project that practises core programming skills: importing modules, string manipulation, input validation and secure randomness.

## Features

- Uses the `secrets` module for cryptographically secure randomness (not `random`)
- Follows NIST SP 800-63-4 (2024): minimum 15 characters, maximum 64
- Validates input so bad entries never crash the program
- Optional symbols (`string.punctuation`)
- Shows password entropy using `E = L × log₂(R)`
- Builds the password with `"".join()` for efficient string handling
- No external libraries or setup needed

## Prerequisites

- [Python 3.6 or newer](https://www.python.org/downloads/) installed on your computer (the `secrets` module was added in 3.6)
- A terminal (Command Prompt, PowerShell, Terminal, or the VS Code terminal)

## How to Run

1. Clone the repository:

   ```bash
   git clone https://github.com/godfrey-scwt/password-generator.git
   ```

2. Move into the project folder:

   ```bash
   cd password-generator
   ```

3. Start the program:

   ```bash
   python password_generator.py
   ```

   > Replace `password_generator.py` with the actual name of your script file.
   > On some systems use `python3` instead of `python`.

## Example Usage

```
Password length (15-64): 20
Include symbols? (y/n): y

Password: q#7Lw!mZ2x@Tn9$bKd4e
Entropy:  131.1 bits
```

## How It Works

The program follows an **Input → Process → Output** structure:

- **Input:** `get_length()` asks for a length and keeps asking until it is a number between 15 and 64
- **Process:** `generate_password()` joins `string.ascii_letters`, `string.digits` (and optionally `string.punctuation`) into a pool, then picks each character with `secrets.choice()`
- **Output:** `entropy_bits()` calculates the strength and the result is printed

The three libraries each have one job:

- `string` supplies the character sets
- `secrets` does the randomizing
- `math` calculates the entropy score (it plays no part in generating the password)

## Design Decisions

- **`secrets` instead of `random`:** `random` uses the Mersenne Twister, which is predictable if the seed is known. `secrets` uses the operating system's secure entropy source.
- **15 to 64 characters:** NIST 2024 sets a 15-character minimum for high-security contexts and requires systems to allow at least 64.
- **No forced "one uppercase, one digit, one symbol" rules:** NIST moved away from these because they create predictable patterns. Strength comes from length and true randomness.

| Length | Character pool | Entropy |
|--------|----------------|---------|
| 15 | Letters + digits (62) | about 89 bits |
| 15 | Letters + digits + symbols (94) | about 98 bits |
| 64 | Letters + digits (62) | about 381 bits |

## Future Improvements

- Blocklist check: screen generated passwords against a list of known compromised passwords, as NIST recommends
- Passphrase mode: generate passwords from random words
- Command-line arguments with `argparse` (for example, `--length 24 --symbols`)
- Generate multiple passwords in one run
- Exclude look-alike characters such as `O`, `0`, `l`, `1` and `I`
- Strength labels (Good / Strong / Excellent) based on entropy
- Copy the password to the clipboard
- Unit tests with `pytest`

## Author

**Godfrey** — [GitHub](https://github.com/godfrey-scwt)

## License

This project is open source and available for learning purposes.
