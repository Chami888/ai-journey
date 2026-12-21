from pathlib import Path
files = [p for p in Path.home().joinpath("ai-journey").rglob("*") if p.is_file() and ".git" not in p.parts]
total_mb = sum(p.stat().st_size for p in files) / 1000000
print(f"{len(files)} files, {total_mb:.2f} MB")