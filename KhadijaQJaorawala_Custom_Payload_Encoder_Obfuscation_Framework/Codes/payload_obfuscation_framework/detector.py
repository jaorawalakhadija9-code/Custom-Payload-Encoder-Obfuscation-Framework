# Simulated signature-based detection
SIGNATURES = [
    "malicious",
    "attack",
    "payload",
    "shell",
    "exploit"
]

def detect(payload: str) -> bool:
    for sig in SIGNATURES:
        if sig.lower() in payload.lower():
            return True
    return False
