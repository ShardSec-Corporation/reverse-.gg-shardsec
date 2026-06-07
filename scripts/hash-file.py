import argparse, hashlib, pathlib
p=argparse.ArgumentParser(description="Calculate SHA256 of a local file.")
p.add_argument("file")
a=p.parse_args()
path=pathlib.Path(a.file)
if not path.is_file(): raise SystemExit(f"Not a file: {path}")
h=hashlib.sha256()
with path.open("rb") as f:
    for chunk in iter(lambda:f.read(65536), b""): h.update(chunk)
print(f"{h.hexdigest()}  {path}")
