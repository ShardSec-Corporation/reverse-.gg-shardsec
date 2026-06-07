import argparse, pathlib
p=argparse.ArgumentParser(description="Show basic ELF information without modifying the file.")
p.add_argument("file"); a=p.parse_args(); data=pathlib.Path(a.file).read_bytes()
if data[:4] != b"\x7fELF": raise SystemExit("Not an ELF file")
cls = "64-bit" if data[4] == 2 else "32-bit" if data[4] == 1 else "unknown"
end = "little" if data[5] == 1 else "big" if data[5] == 2 else "unknown"
print(f"ELF file: class={cls} endian={end}")
