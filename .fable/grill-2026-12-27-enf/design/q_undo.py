"""Which test fails when a part of the command or the fill is undone. 
q_undo.py WORK [TEXT ...]   WORK gets a copy of the crate and its build; TEXT picks the parts with that in their name. Log: q.log.
Every copy gets new file dates: with the old ones cargo tests the program of the run before."""
import subprocess, shutil, os, sys, re
SP=os.path.abspath(sys.argv[1]); SRC=os.path.join(os.path.dirname(os.path.abspath(__file__)),"../../../code"); C=SP+"/undone/code"; L="src/lib.rs"; M_="src/main.rs"
M=[("control",[]),
 ("exit 3 becomes 0",[(M_,"const TRACE_REMAINS: u8 = 3;","const TRACE_REMAINS: u8 = 0;")]),
 ("notch at the centre only",[(L,"for f in [low, line.centre_hz, high].map(|f| kf * f) {","let _ = (low, high);\n    for f in [line.centre_hz].map(|f| kf * f) {")]),
 ("always without 50",[(L,"for centre_hz in [50.0, 60.0] {\n        let line","for centre_hz in [60.0] {\n        let line")]),
 ("always without 60",[(L,"for centre_hz in [50.0, 60.0] {\n        let line","for centre_hz in [50.0] {\n        let line")]),
 ("always at a tenth width",[(L,"notch_width_hz: 0.5 * s.notch_width_hz","notch_width_hz: 0.1 * s.notch_width_hz")]),
 ("always at full width",[(L,"notch_width_hz: 0.5 * s.notch_width_hz","notch_width_hz: s.notch_width_hz")]),
 ("re-check reads memory, not the file",[(M_,"    a.channels = wav::decode(&bytes).map_err(|e| e.to_string())?.channels;\n","")]),
 ("overwrite allowed",[(M_,"    if fs::symlink_metadata(output).is_ok() {","    if false {"),(M_,'    fs::File::create_new(output).map_err(|e| format!("{output}: {e}"))?;\n',"")]),
 ("same noise twice",[(L,"fn white_noise(n: usize) -> Result<Vec<f64>, RngUnavailable> {","fn white_noise(n: usize) -> Result<Vec<f64>, RngUnavailable> {\n    if n > 0 { let mut z = 9u64; return Ok((0..n).map(|_| { z = z.wrapping_mul(6364136223846793005).wrapping_add(1); (z >> 40) as f64 / 4e6 - 2.0 }).collect()); }")]),
 ("no cleanup",[(M_,"    if written.is_err() {\n        let _ = fs::remove_file(output);\n    }\n","")]),
 ("written in place",[(M_,'    fs::File::create_new(output).map_err(|e| format!("{output}: {e}"))?;\n    let written = fs::File::create_new(&partial)','    let partial = output.to_string();\n    let written = fs::File::create_new(&partial)')]),
 ("no permissions",[(M_,".and_then(|like| file.set_permissions(like.permissions()))",".map(|_| ())")]),
]
for name,edits in [m for m in M if len(sys.argv)==2 or any(w in m[0] for w in sys.argv[2:])]:
    shutil.rmtree(C,ignore_errors=True); shutil.copytree(SRC,C,copy_function=shutil.copy,ignore=shutil.ignore_patterns("target"))
    for f,a,b in edits:
        p=C+"/crates/subrosa-enf/"+f; s=open(p).read(); assert s.count(a)==1,(name,s.count(a),a); open(p,"w").write(s.replace(a,b))
    r=subprocess.run(["cargo","+stable","test","--no-fail-fast","-p","subrosa-enf","--lib","--test","cli"],cwd=C,env=dict(os.environ,CARGO_TARGET_DIR=SP+"/vtarget"),capture_output=True,text=True); o=r.stdout+r.stderr
    open(SP+"/undone.txt","w").write(o)
    print("   free MB",shutil.disk_usage(SP).free>>20,"|",[l[:200] for l in o.splitlines() if "panicked" in l or "No space" in l or "os error" in l],flush=True)
    print(name,"| rc",r.returncode,"| compiled","could not compile" not in o,"| results",re.findall(r"(\d+ passed; \d+ failed)",o),"| failed",sorted(set(re.findall(r"^test (\S+) \.\.\. FAILED",o,re.M))),flush=True)
