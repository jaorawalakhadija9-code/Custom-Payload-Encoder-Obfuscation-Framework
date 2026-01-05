from encoder import base64_encode, xor_encode, rot13_encode
from obfuscator import random_insertion, split_and_concat, escape_sequence
from detector import detect
from reporter import generate_report

def main():
    payload = "malicious_payload_example"

    print("Original Payload:", payload)

    # Encoding
    encoded = base64_encode(payload)
    # encoded = xor_encode(payload, 5)
    # encoded = rot13_encode(payload)

    # Obfuscation
    obfuscated = random_insertion(encoded)
    # obfuscated = split_and_concat(encoded)
    # obfuscated = escape_sequence(encoded)

    # Detection
    detected_original = detect(payload)
    detected_modified = detect(obfuscated)

    # Report
    generate_report(payload, obfuscated, detected_original, detected_modified)

if __name__ == "__main__":
    main()
