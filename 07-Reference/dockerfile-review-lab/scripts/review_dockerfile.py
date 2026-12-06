#!/usr/bin/env python3
"""Review basic Dockerfile patterns offline; not a complete Dockerfile parser."""
import argparse
from pathlib import Path

def review(text):
    rules=[];saw_user=False
    for n,line in enumerate(text.splitlines(),1):
        trimmed=line.strip()
        if not trimmed or trimmed.startswith('#'):continue
        parts=trimmed.split(None,1)
        if len(parts)!=2:continue
        instruction,value=parts[0].upper(),parts[1].strip()
        if instruction=='FROM':
            image=value.split()[0]
            if image.lower()!='scratch' and ('@sha256:' not in image) and (':' not in image or image.endswith(':latest')):
                rules.append((n,'D001'))
        if instruction=='USER':saw_user=True
        if instruction=='ADD':rules.append((n,'D003'))
    if not saw_user:rules.append((0,'D002'))
    return rules

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('dockerfile')
    a=p.parse_args()
    try: issues=review(Path(a.dockerfile).read_text(encoding='utf-8'))
    except OSError as exc:p.error(str(exc))
    for line,code in issues:print(f'{a.dockerfile}:{line}: {code}')
    print(f'{len(issues)} review finding(s)')
    return int(bool(issues))
if __name__=='__main__':raise SystemExit(main())
