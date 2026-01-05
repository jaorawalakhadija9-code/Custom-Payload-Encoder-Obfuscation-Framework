def generate_report(original, modified, detected_original, detected_modified):
    print("\n========= REPORT =========")
    print(f"Original Payload      : {original}")
    print(f"Detected (Original)   : {detected_original}")
    print("--------------------------")
    print(f"Modified Payload      : {modified}")
    print(f"Detected (Modified)   : {detected_modified}")
    print("==========================\n")
