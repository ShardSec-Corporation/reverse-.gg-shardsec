import argparse, pathlib, string
p=argparse.ArgumentParser(description="Extract basic readable strings from a local file.")
p.add_argument("file"); p.add_argument("--min", type=int, default=4)
a=p.parse_args(); data=pathlib.Path(a.file).read_bytes(); chars=set(bytes(string.printable,"ascii"))
buf=[]
for b in data:
    if b in chars and b not in b"\r\n\t\x0b\x0c": buf.append(chr(b))
    else:
        if len(buf)>=a.min: print("".join(buf))
        buf=[]
if len(buf)>=a.min: print("".join(buf))
