import argparse, hashlib, pathlib
p=argparse.ArgumentParser(description="Create SHA256 inventory for files in a folder.")
p.add_argument("folder"); a=p.parse_args(); root=pathlib.Path(a.folder)
for path in sorted(x for x in root.rglob("*") if x.is_file()):
    h=hashlib.sha256(path.read_bytes()).hexdigest()
    print(f"{h}  {path}")
