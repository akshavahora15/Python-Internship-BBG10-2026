from pathlib import Path

backup = Path("backup")

if backup.exists():
    print("backup folder already exists")
else:
    backup.mkdir()
    print("backup folder created")