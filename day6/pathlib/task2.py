from pathlib import Path

notes = Path("notes.txt")

if not notes.exists():
    notes.write_text("Hello, this is notes.txt\n")
    print("notes.txt created")

print("Size:", notes.stat().st_size, "bytes")
print("Suffix:", notes.suffix)