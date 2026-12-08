"""Make.fun contest entry: mini-office-one-liner."""

import os

MAX_CHARS = 280

ENTRY_TEXT = "Half the office is wearing noise-canceling headphones to block out the mechanical keyboards of the other half wearing noise-canceling headphones."

def main():
    assert 1 <= len(ENTRY_TEXT) <= MAX_CHARS, f"ENTRY_TEXT must be between 1 and {MAX_CHARS} characters"
    assert ENTRY_TEXT.strip(), "ENTRY_TEXT must be non-blank"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
        
    os.chmod(output_path, 0o644)
    print(len(ENTRY_TEXT))

if __name__ == "__main__":
    main()
