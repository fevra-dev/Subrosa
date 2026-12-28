"""How often `scrub`'s self-check (src/own_trace.rs) refuses steady hum by chance and modulated hum rightly. Builds a copy of the
crate in WORK that keeps each statistic, with l_self.rs as its command, then runs: l_self.py WORK KIND SECONDS WANDER_HZ LEVEL FILES
KIND is steady, ride, stereo or right (only the right channel modulated). STEP=4 in the environment gives the coarser copies.
"refused" is the self-check, "true log" the same check with the true drift, "blind" the search in `check`. Log: l.log."""
import os, shutil, subprocess, sys
D=os.path.dirname(os.path.abspath(__file__)); W=os.path.abspath(sys.argv[1]); C=W+'/l_self'
def sub(s,a,b):
    assert s.count(a)==1,(s.count(a),a); return s.replace(a,b)
shutil.rmtree(C,ignore_errors=True); shutil.copytree(D+'/../../../code/crates/subrosa-enf/src',C+'/src'); os.remove(C+'/src/main.rs')
shutil.copy(D+'/l_self.rs',C+'/exp.rs')
open(C+'/Cargo.toml','w').write('[package]\nname="enfexp"\nversion="0.1.0"\nedition="2021"\n[[bin]]\nname="exp"\npath="exp.rs"\n[dependencies]\ngetrandom="=0.2.16"\n[workspace]\n')
p=C+'/src/own_trace.rs'; s=open(p).read(); empty='[[(); 2]; 2].map(|row| row.map(|()| vec![0.0; copies.len()]));\n'
s=sub(s,'    for x in signals {\n','    LOG.with(|l| l.borrow_mut().clear());\n    for x in signals {\n        let mut mine = '+empty)
s=sub(s,'                let ours = replaced.contains(k);\n','                let ours = replaced.contains(k);\n                for (n, v) in one.iter().enumerate() { mine[kind][1][n] += v / typical; if ours { mine[kind][0][n] += v / typical; } }\n')
s=sub(s,'            }\n        }\n    }\n    let first =','            }\n        }\n        LOG.with(|l| l.borrow_mut().push(mine));\n    }\n    let first =')
s=sub(s,'(span / SHIFTS as f64).max(1.0)','(span / SHIFTS as f64).max(std::env::var("STEP").map_or(1.0, |v| v.parse().unwrap()))')
s=sub(s,'impl Trace {\n','impl Trace {\n    pub fn of(drift: Vec<f64>, rate: f64) -> Self { Trace { drift, rate, chosen_to_fit: false } }\n')
open(p,'w').write(s+'\nthread_local! { pub static LOG: std::cell::RefCell<Vec<[[Vec<f64>; 2]; 2]>> = const { std::cell::RefCell::new(Vec::new()) }; }\n')
subprocess.run(['cargo','+stable','build','-q','--release'],cwd=C,env=dict(os.environ,CARGO_TARGET_DIR=W+'/target'),check=True)
subprocess.run([W+'/target/release/exp',*sys.argv[2:]],check=True)
