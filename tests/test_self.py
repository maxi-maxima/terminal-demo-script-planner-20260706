import tempfile, subprocess, sys
from pathlib import Path
p=Path(tempfile.mkdtemp())/'README.md'
p.write_text('```bash\n$ tool --help\n$ rm -rf /\n```')
r=subprocess.run([sys.executable,'terminal_demo_script_planner.py',str(p)],text=True,capture_output=True)
assert r.returncode==0 and 'SKIPPED unsafe command' in r.stdout and 'tool --help' in r.stdout
print('self-test passed')
