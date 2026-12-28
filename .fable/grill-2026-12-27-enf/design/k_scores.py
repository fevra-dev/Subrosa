"""Scores of the crate's own blind search (src/blind.rs), which the command does not print. Builds a copy of the crate with one
line added that prints them, in WORK, then: k_scores.py WORK [after] [short] [sens] [tone] [carriers]. Log: k.log."""
import sys, os, re, shutil, subprocess, time
from collections import Counter
import numpy as np
from enflib import save, hum
from attack import logs_for
import b_side
D=os.path.abspath(sys.argv[1]); which=sys.argv[2:]; R=8000; E=D+'/target/release/subrosa-enf'
def build():
    code=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../code'); copy=D+'/copy'
    shutil.rmtree(copy,ignore_errors=True); os.makedirs(copy)
    for x in ('Cargo.toml','Cargo.lock'): shutil.copy(f'{code}/{x}',copy)
    shutil.copytree(code+'/crates',copy+'/crates')
    p=copy+'/crates/subrosa-enf/src/lib.rs'; s=open(p).read(); a='        for (best, line) in lines.iter_mut()'
    assert s.count(a)==1
    say='        eprintln!("DBG comb {:?} {:.1} side {:?} {:.1} ", found.harmonics.grid, found.harmonics.score, found.sidebands.grid, found.sidebands.score);\n'
    open(p,'w').write(s.replace(a,say+a))
    subprocess.run(['cargo','+stable','build','-q','--release','-p','subrosa-enf'],cwd=copy,env=dict(os.environ,CARGO_TARGET_DIR=D+'/target'),check=True)
build()
def scores(txt): return [(float(a),float(b)) for a,b in re.findall(r'DBG comb \S+ (\S+) side \S+ (\S+) ',txt)]
def go(cmd,x,extra=()):
    f=D+'/x%d.wav'%os.getpid(); o=D+'/x%d.o.wav'%os.getpid(); save(f,x,R,'f32')
    if os.path.exists(o): os.remove(o)
    a=[E,cmd,f]+([o] if cmd=='scrub' else [])+list(extra); t=time.time()
    p=subprocess.run(a,capture_output=True,text=True); return p.returncode,scores(p.stdout+p.stderr),time.time()-t
def noise(s,secs): return .01*np.random.default_rng(s).standard_normal(secs*R)
def H(s,secs,ks,lev,f0=50.): return hum(secs*R,R,f0,logs_for(s,secs=max(180,secs+5))[0],ks,lev)
A=list(range(1,21))
if 'after' in which:
    for name,lev,ks,ex in (('always, no hum',0,[1],['--always']),('.02 on 3',.02,[1,2,3],[]),('.02 on 20',.02,A,[]),('.02 on 20 always',.02,A,['--always'])):
        r=[go('scrub',noise(s,60)+H(s,60,ks,lev),ex) for s in (1,2,3,4)]
        print(name,'| rc',[a for a,_,_ in r],'| last comb,side',[b[-1] if b else None for _,b,_ in r],'| searches',[len(b) for _,b,_ in r],'| s',[round(t) for *_,t in r],flush=True)
if 'short' in which:
    for secs in (16,20,30,60):
        q=np.array([go('check',noise(900+s,secs))[1][0] for s in range(60)])
        print(f'no hum {secs} s, 60 files: comb max {q[:,0].max()} side max {q[:,1].max()}',flush=True)
if 'sens' in which:
    for lev,ks in ((.00025,A),(.000125,A),(.00006,A),(.00025,[1,2,3])):
        print('quiet',lev,len(ks),[go('check',noise(s,120)+H(s,120,ks,lev))[1] for s in (1,2,3,4)],flush=True)
    for lev in (.02,.005,.001):
        r=[]
        for s in (1,2,3,4):
            rng=np.random.default_rng(s); b_side.n=120*R
            x=noise(s,120)+H(s,120,[1,2,3],lev); x=x*b_side.agc(rng,x); rc,q,_=go('scrub',x); r.append((rc,q[-1] if q else None))
        print('ridden hum',lev,'after scrub',r,flush=True)
if 'tone' in which:
    t=np.arange(30*R)/R; worst=[]
    for f in np.arange(34,212,1.0):
        a,b=go('check',noise(1,30)+.02*np.sin(2*np.pi*f*t))[:2]
        if b and (b[0][0]>=4 or b[0][1]>=4): worst.append((f,a,b[0]))
    print('steady tones, score 4 or more:',worst,flush=True)
if 'carriers' in which:
    c=Counter(); n=16; hit=Counter()
    for s in range(n):
        f=D+f'/c{os.getpid()}.wav'; o=f+'.o.wav'; save(f,noise(500+s,120)+H(500+s,120,[2,4,6],.0003),R,'f32')
        p=subprocess.run([E,'scrub',f,o],capture_output=True,text=True).stdout; os.remove(o)
        m=re.search(r'replaced harmonics \[(.*?)\]',p); ks=[int(v) for v in m[1].split(',')] if m else []
        hit.update(k for k in ks if k in(2,4,6)); c.update(k for k in ks if k not in(2,4,6))
    print('files',n,'hum harmonics chosen',dict(hit),'empty ones chosen',dict(c),'rate',sum(c.values())/(17*n))
