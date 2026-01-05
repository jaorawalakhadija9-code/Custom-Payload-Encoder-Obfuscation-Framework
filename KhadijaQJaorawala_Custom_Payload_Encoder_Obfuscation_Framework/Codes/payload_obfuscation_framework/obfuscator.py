import random
import string

# Random character insertion
def random_insertion(payload: str) -> str:
    obfuscated = ""
    for char in payload:
        obfuscated += char
        if random.choice([True, False]):
            obfuscated += random.choice(string.ascii_letters)
    return obfuscated

# Character splitting & concatenation
def split_and_concat(payload: str) -> str:
    return "+".join(payload)

# Escape sequence obfuscation
def escape_sequence(payload: str) -> str:
    return ''.join(f"\\x{ord(c):02x}" for c in payload)
