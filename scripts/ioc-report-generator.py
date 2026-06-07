import argparse, datetime
p=argparse.ArgumentParser(description="Generate a Markdown IOC report with fictitious indicators.")
p.add_argument("--output", default="ioc-report.md"); a=p.parse_args()
content=f"""# IOC Report\n\nGenerated: {datetime.datetime.utcnow().isoformat()}Z\n\n## Hashes\n- fictitious-sha256-demo\n\n## Domains fictifs\n- lab.example.invalid\n\n## Chemins de lab\n- C:\\Lab\\demo.txt\n\n## Notes\nIndicateurs fictifs pour entraînement défensif uniquement.\n"""
open(a.output,"w",encoding="utf-8").write(content)
print(f"Wrote {a.output}")
