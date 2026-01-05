import base64

# Base64 Encoding
def base64_encode(payload: str) -> str:
    return base64.b64encode(payload.encode()).decode()

# XOR Encoding
def xor_encode(payload: str, key: int) -> str:
    return ''.join(chr(ord(char) ^ key) for char in payload)

# ROT13 Encoding
def rot13_encode(payload: str) -> str:
    result = ""
    for char in payload:
        if char.isalpha():
            offset = 65 if char.isupper() else 97
            result += chr((ord(char) - offset + 13) % 26 + offset)
        else:
            result += char
    return result
