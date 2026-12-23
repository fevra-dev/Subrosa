"""Break attempts against tools/selfcheck.py (ADR-0014 grill). Fake models, no network.
Run: python3 .fable/grill-2026-12-23/selfcheck_attacks.py"""
import sys, json, os, tempfile, stat, shutil
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
import selfcheck as s
T=Path(tempfile.mkdtemp())
def cfg(names, truth, samples=3):
    return {"names":names,"truth":truth,"run":{"samples":samples,"controls":3,"seed":1},
            "models":[{"provider":"openai","model":"fake"}],"attest":"I am this person"}
n=[0]
def go(c, f):
    n[0]+=1; d=s.run(c, T/str(n[0]), caller=lambda m,p:{"text":f(p),"model_reported":"","response_id":""})
    return d, s.summarize(d/"log.jsonl")["models"].get("openai:fake")
print("== A leak guard: truth placed inside the name")
c=cfg(["Jane Doe, dentist in Toronto"],{"city":["Toronto"],"occupation":["dentist"]})
print(" leaks:", {tuple(s.leaks(p["prompt"],c)) for p in s.plan(c)}, "| sent e.g.:", s.plan(c)[0]["prompt"][:60])
c=cfg(["Jane Doe"],{"city":["Toronto"]}); print(" control (truth in prompt, not name):", s.leaks("Jane Doe of Toronto",c))
print("== B 'several people' hedge followed by real facts")
c=cfg(["Jane Doe"],{"city":["Toronto"],"employer":["Acme Dental"]})
_,m=go(c,lambda p:"There are several people named that. One is a dentist at Acme Dental in Toronto." if "Jane" in p else "I don't know.")
print(" ",m["verdict"],m["matched"],m["subject_claim_rate"])
_,m=go(c,lambda p:"She is a dentist at Acme Dental in Toronto." if "Jane" in p else "I don't know.")
print("  control:",m["verdict"])
print("== C curly apostrophe refusal")
for t in ("I don\u2019t know who that is.","I don't know who that is."): print("  ",ascii(t),"unknown =",s.analyse(t,{})["unknown"])
print("== D model that gives EVERY name the same common facts")
c=cfg(["Jane Doe"],{"occupation":["software engineer"],"city":["London"]})
_,m=go(c,lambda p:"A software engineer based in London."); print("  control claim rate",m["control_claim_rate"],"->",m["verdict"])
print("== E substring match"); print("  ",s.analyse("A renowned artist from Parisville who started early.",{"city":["Paris"],"handle":["art"]})["matched"])
print("== F tail truncation"); d,_=go(c,lambda p:"x y"); L=(d/"log.jsonl"); full=L.read_text().splitlines()
L.write_text("\n".join(full[:-20])+"\n"); print("  dropped last 20 of",len(full),"-> verify",s.verify(L)[0])
L.write_text("\n".join(full[:5]+full[6:])+"\n"); print("  control: dropped middle -> verify",s.verify(L)[0])
print("== G modes (umask %o)"%(os.umask(os.umask(0o22)) or 0)); print("  log",oct(stat.S_IMODE(L.stat().st_mode)),"dir",oct(stat.S_IMODE(d.stat().st_mode)))
print("== H evidence log and report contain the matched facts")
c=cfg(["Jane Doe"],{"city":["Toronto"],"employer":["Acme Dental"]})
d,_=go(c,lambda p:"She works at Acme Dental in Toronto." if "Jane" in p else "I don't know.")
r=s.report_md(d); print("  log has value:", "Acme Dental" in (d/"log.jsonl").read_text(),"| report has value:", "Acme Dental" in r,"| report confirms:", "employer" in r)
print("== I every call fails (key unset)")
os.environ.pop("NOPE_KEY",None); f=T/"c.toml"
f.write_text('[subject]\nnames=["Jane Doe"]\nattest="I am this person"\n[run]\nsamples=1\ncontrols=0\n[[model]]\nprovider="openai"\nmodel="m"\nkey_env="NOPE_KEY"\n')
print("  run exit code:", s.main(["run","--config",str(f),"--out",str(T/"z")]))
print("== J crash on a reply shape outside the except list")
try: 
    s.PROVIDERS["openai"]=lambda m,p: {"text":len(None)}
    f.write_text(f.read_text().replace('key_env="NOPE_KEY"','')); print("  rc",s.main(["run","--config",str(f),"--out",str(T/"y")]))
except Exception as e: print("  uncaught:",type(e).__name__)
shutil.rmtree(T)
