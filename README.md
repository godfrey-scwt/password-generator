# password-generator

A command-line Random Password Generator that creates secure passwords following the NIST 2024 guidelines.

## Description

password-generator is a small terminal application. When you run it, you choose a password length and it instantly generates a random password using letters, numbers and symbols, then shows how strong that password is in bits.

- **Choose a length** between 15 and 64 characters
- **Get a random password** drawn from all 94 printable characters
- **See the entropy** (strength) of the password it generates

It's a project that practises core programming skills: importing modules, string manipulation, input validation and secure randomness.

## Features

- Uses the `secrets` module for cryptographically secure randomness (not `random`)
- Follows NIST SP 800-63-4 (2024): minimum 15 characters, maximum 64
- Draws from the full character set every time: lowercase, uppercase, digits and symbols
- Validates input so bad entries never crash the program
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

Password: q#7Lw!mZ2x@Tn9$bKd4e
Entropy:  131.1 bits
```

## How It Works

The program follows an **Input → Process → Output** structure:

- **Input:** `get_length()` asks for a length and keeps asking until it is a number between 15 and 64
- **Process:** `generate_password()` picks each character from the full pool (`string.ascii_letters + string.digits + string.punctuation`) using `secrets.choice()`
- **Output:** `entropy_bits()` calculates the strength and the result is printed

The three libraries each have one job:

- `string` supplies the character sets
- `secrets` does the randomizing
- `math` calculates the entropy score (it plays no part in generating the password)

## Design Decisions

- **`secrets` instead of `random`:** `random` uses the Mersenne Twister, which is predictable if the seed is known. `secrets` uses the operating system's secure entropy source.
- **15 to 64 characters:** NIST 2024 sets a 15-character minimum for high-security contexts and requires systems to allow at least 64. The project brief's original example used 8 characters, but the NIST update retires the 8-character minimum, so this project deliberately rejects anything shorter than 15.
- **No forced "one uppercase, one digit, one symbol" rules:** NIST moved away from these because they create predictable patterns. Strength comes from length and true randomness.
- **Full character set, no symbols toggle:** every password draws from all 94 characters, which gives the largest pool without imposing any composition rule.

| Length | Character pool | Entropy |
|--------|----------------|---------|
| 15 | 94 characters | about 98 bits |
| 20 | 94 characters | about 131 bits |
| 64 | 94 characters | about 419 bits |

## Future Improvements

- Blocklist check: screen generated passwords against a list of known compromised passwords, as NIST recommends (a large `blocklist.txt` should be added to `.gitignore`)
- Optional symbols toggle for websites that reject certain special characters
- Passphrase mode: generate passwords from random words
- Command-line arguments with `argparse` (for example, `--length 24`)
- Generate multiple passwords in one run
- Exclude look-alike characters such as `O`, `0`, `l`, `1` and `I`
- Strength labels (Good / Strong / Excellent) based on entropy
- Copy the password to the clipboard
- Unit tests with `pytest`

## Author

**Godfrey** — [GitHub](https://github.com/godfrey-scwt)

## License

This project is open source and available for learning purposes.
