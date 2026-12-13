import math
import secrets
import string

MIN_LENGTH = 15   # NIST 2024: minimum for high-security contexts
MAX_LENGTH = 64   # NIST 2024: systems must allow at least 64


def get_length():
    """Phase 1: Input + validation."""
    while True:
        raw = input(f"Password length ({MIN_LENGTH}-{MAX_LENGTH}): ").strip()
        try:
            length = int(raw)
        except ValueError:
            print("Please enter a whole number.")
            continue
        if MIN_LENGTH <= length <= MAX_LENGTH:
            return length
        print(f"Length must be between {MIN_LENGTH} and {MAX_LENGTH}.")


def generate_password(length, use_symbols=False):
    """Phase 2: Pure random selection, no forced composition rules."""
    pool = string.ascii_letters + string.digits
    if use_symbols:
        pool += string.punctuation
    password = "".join(secrets.choice(pool) for _ in range(length))
    return password, len(pool)


def entropy_bits(length, pool_size):
    """Phase 3: E = L * log2(R)."""
    return length * math.log2(pool_size)


def main():
    length = get_length()
    symbols = input("Include symbols? (y/n): ").strip().lower() == "y"
    password, pool_size = generate_password(length, symbols)
    print(f"\nPassword: {password}")
    print(f"Entropy:  {entropy_bits(length, pool_size):.1f} bits")


if __name__ == "__main__":
    main()
