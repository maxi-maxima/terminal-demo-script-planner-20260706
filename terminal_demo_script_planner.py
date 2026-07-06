#!/usr/bin/env python
import argparse, re, shlex
from pathlib import Path
DANGEROUS=re.compile(r'\b(rm\s+-rf|curl\s+.*\|\s*sh|sudo|mkfs|dd\s+if=|:(){)')
def extract(text):
    cmds=[]
    for block in re.findall(r'```(?:bash|sh|shell)?\n(.*?)```', text, re.S|re.I):
        for line in block.splitlines():
            line=line.strip()
            if line.startswith('$ '): line=line[2:]
            if line and not line.startswith('#'): cmds.append(line)
    return cmds
def plan(cmds):
    out=['#!/usr/bin/env bash','set -euo pipefail','echo "Terminal demo starting"']
    for i,c in enumerate(cmds,1):
        safe=not DANGEROUS.search(c)
        out += [f'echo', f'echo "### Step {i}: {c.replace(chr(34), chr(92)+chr(34))}"']
        out.append(c if safe else f'echo "SKIPPED unsafe command: {c}"')
    return '\n'.join(out)+'\n'
def main():
    ap=argparse.ArgumentParser(description='Plan a safe terminal demo script from README examples')
    ap.add_argument('readme'); ap.add_argument('-o','--output')
    a=ap.parse_args(); cmds=extract(Path(a.readme).read_text(errors='ignore')); script=plan(cmds)
    if a.output: Path(a.output).write_text(script); print(f'wrote {a.output} with {len(cmds)} steps')
    else: print(script)
    return 0
if __name__=='__main__': raise SystemExit(main())
