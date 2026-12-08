"""Time admission of one signed high-budget block on C. No network traffic."""
import argparse
import os
import statistics
import subprocess
import sys
from pathlib import Path
example=Path(__file__).resolve().parent
root=example.parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("output", type=Path)
parser.add_argument("--reads", type=int, default=250000, help="loop count in the measured block")
args = parser.parse_args()
if not 0 <= args.reads < 1 << 64:
    parser.error("--reads must be a U64")
out=args.output.resolve()
for mode in ["price","hash-price"]:
    dest=out/mode
    dest.mkdir(parents=True)
    exe=dest/"fixture"
    subprocess.run(["cc","-std=gnu11","-O2","-pthread","-I",str(root/"clang"),
                    str(example/"fixture.c"),"-lm","-o",str(exe)],check=True)
    subprocess.run([sys.executable,str(example/"cases.py"),str(dest),mode,"stress",str(args.reads)],check=True)
    samples=[]
    for _ in range(7):
        run=subprocess.run([str(exe),"6"],cwd=dest,capture_output=True,text=True,check=True,
                           env={**os.environ,"MEASURE_BLOCK":"1"})
        rows=[line.split(maxsplit=8) for line in run.stdout.splitlines()]
        assert all(row[8]=="ok" for row in rows) and rows[6][4]=="0/0", rows[6]
        samples.append(float(run.stderr.strip()))
    work=int(rows[6][1])-int(rows[5][1])-2*int(rows[0][1])
    print(mode,"reads",args.reads,"tx_work",work,"limit",1<<28,"median_ms",
          statistics.median(samples),"range_ms",min(samples),max(samples),"samples",samples,flush=True)
