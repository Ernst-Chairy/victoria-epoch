"""Package only original mod content, with a deterministic archive layout."""
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
from hashlib import sha256
import argparse

root=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser()
parser.add_argument("--output",type=Path,default=root/"dist/victoria-epoch-0.1.0-alpha.2.zip")
args=parser.parse_args()
mod=root/"mod"
files=sorted(p for p in mod.rglob("*") if p.is_file())
assert len(files)==10
args.output.parent.mkdir(parents=True,exist_ok=True)
with ZipFile(args.output,"w",compression=ZIP_DEFLATED) as z:
    for p in files:
        entry=ZipInfo("victoria-epoch-preview/"+p.relative_to(mod).as_posix(),date_time=(1980,1,1,0,0,0))
        entry.compress_type=ZIP_DEFLATED
        entry.external_attr=0o644<<16
        z.writestr(entry,p.read_bytes())
with ZipFile(args.output) as z:
    assert z.testzip() is None
    for p in files:
        assert z.read("victoria-epoch-preview/"+p.relative_to(mod).as_posix())==p.read_bytes()
print(args.output,sha256(args.output.read_bytes()).hexdigest())
