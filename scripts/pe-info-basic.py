import argparse, pathlib, struct
p=argparse.ArgumentParser(description="Show basic PE information without modifying the file.")
p.add_argument("file"); a=p.parse_args(); data=pathlib.Path(a.file).read_bytes()
if data[:2]!=b"MZ": raise SystemExit("Not an MZ/PE-looking file")
off=struct.unpack_from("<I", data, 0x3C)[0]
if data[off:off+4]!=b"PE\0\0": raise SystemExit("PE signature not found")
machine, sections = struct.unpack_from("<HH", data, off+4)
print(f"PE file: machine=0x{machine:04x} sections={sections}")
