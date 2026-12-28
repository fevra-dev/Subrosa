use std::f64::consts::PI; use enfexp::*;
struct R(u64); impl R{fn u(&mut self)->f64{self.0=self.0.wrapping_mul(6364136223846793005).wrapping_add(1442695040888963407);(self.0>>11) as f64/(1u64<<53) as f64} fn g(&mut self)->f64{(0..6).map(|_|self.u()).sum::<f64>()*1.4142-3.0*1.4142}}
fn cycles(seed:u64,rms:f64,n:usize,f0:f64)->Vec<f64>{let mut r=R(seed*7919+13);for _ in 0..20{r.u();}
 let sw:Vec<(f64,f64,f64)>=(0..12).map(|_|{let p=6.0*15f64.powf(r.u());(1.0/p,2.0*PI*r.u(),rms*(2.0/12.0f64).sqrt()*p/(2.0*PI))}).collect();
 (0..n).map(|i|{let t=i as f64/8000.0;f0*t+sw.iter().map(|(f,p,a)|a*(2.0*PI*f*t+p).sin()).sum::<f64>()}).collect()}
fn ride(n:usize)->Vec<f64>{let s:Vec<f64>=(0..n).map(|i|{let t=2.0*PI*i as f64/8000.0;[1.7,2.9,4.3,5.9,7.6].iter().map(|f|(f*t).sin()).sum()}).collect();let q=(s.iter().map(|v|v*v).sum::<f64>()/n as f64).sqrt();s.iter().map(|v|(0.35*v/q).exp()).collect()}
fn hum(c:&[f64],l:f64)->Vec<f64>{c.iter().map(|c|(1..=3).map(|k|l*(2.0*PI*k as f64*c).sin()).sum()).collect()}
fn noise(seed:u64,n:usize)->Vec<f64>{let mut r=R(seed+900);(0..n).map(|_|0.01*r.g()).collect()}
fn make(kind:&str,secs:usize,rms:f64,lev:f64,seed:u64)->Vec<Vec<f32>>{let n=secs*8000;let h=hum(&cycles(seed,rms,n,50.0),lev);let e=noise(seed,n);let g=ride(n);
 let f=|v:Vec<f64>|v.into_iter().map(|x|x as f32).collect::<Vec<f32>>();
 match kind{"steady"=>vec![f((0..n).map(|i|e[i]+h[i]).collect())],"ride"=>vec![f((0..n).map(|i|g[i]*(e[i]+h[i])).collect())],
 "stereo"=>{let e2=noise(seed+5000,n);vec![f((0..n).map(|i|e[i]+h[i]).collect()),f((0..n).map(|i|e2[i]+0.7*h[i]).collect())]}
 "right"=>{let e2=noise(seed+5000,n);vec![f((0..n).map(|i|e[i]+h[i]).collect()),f((0..n).map(|i|g[i]*(e2[i]+0.25*h[i])).collect())]} _=>panic!()}}
fn main(){let a:Vec<String>=std::env::args().skip(1).collect();let (kind,secs,rms,lev,n)=(a[0].clone(),a[1].parse::<usize>().unwrap(),a[2].parse::<f64>().unwrap(),a[3].parse::<f64>().unwrap(),a[4].parse::<u64>().unwrap());
 let rows:Vec<_>=(0..4u64).map(|w|{let kind=kind.clone();std::thread::spawn(move||{let mut out=vec![];for seed in (1..=n).filter(|s|s%4==w){let mut x=make(&kind,secs,rms,lev,seed);let s=Settings::default();
  let done=scrub(&mut x,8000,&s).unwrap();let mut row=vec![];let c=cycles(seed,rms,secs*8000,50.0);
  let blind=analyse(&x,8000,&s).verdict==Verdict::Found;
  for d in &done{let mut t=d.clone();t.trace=Some(own_trace::Trace::of((0..secs*32-1).map(|i|(c[(i+1)*250]-c[i*250])*32.0-d.centre_hz).collect(),32.0));let tv=still_readable(&x,8000,&t,&s)==Verdict::Found;let v=still_readable(&x,8000,d,&s);let log=own_trace::LOG.with(|l|l.borrow().clone());
   let rank=|v:&Vec<f64>|v[1..].iter().filter(|o|**o>=v[0]).count();
   let copies=log.first().map_or(0,|l|l[0][0].len()-1);
   let sum=|sig:&[usize],k:usize,h:usize|{let mut t=vec![0.0;copies+1];for &i in sig{for(a,b) in t.iter_mut().zip(&log[i][k][h]){*a+=b;}}t};
   let all:Vec<usize>=(0..log.len()).collect();
   let r=|sig:&[usize]|[rank(&sum(sig,0,0)),rank(&sum(sig,0,1)),rank(&sum(sig,1,0)),rank(&sum(sig,1,1))];
   row.push((tv,v==Verdict::Found,copies,r(&[0]),r(&all)));}
  out.push((seed,blind,row));}out})}).collect::<Vec<_>>().into_iter().flat_map(|h|h.join().unwrap()).collect();
 let m=rows.len();let any=|f:&dyn Fn(&(u64,bool,Vec<(bool,bool,usize,[usize;4],[usize;4])>))->bool|rows.iter().filter(|r|f(r)).count();
 let st=|w:usize,i:usize|any(&|r|r.2.iter().any(|d|(if w==0{d.3}else{d.4})[i]==0));
 println!("{:6} {secs:3}s rms {rms:<5} lev {lev:<6} copies {:3} | refused {:3}/{m}, true log {:3} (blind {:3}; self only {:3}) | mix only: carr ours {} all {} side ours {} all {} any {} | all signals: {} {} {} {} | passes {}",kind,rows[0].2.first().map_or(0,|d|d.2),
  any(&|r|r.2.iter().any(|d|d.1)),any(&|r|r.2.iter().any(|d|d.0)),any(&|r|r.1),any(&|r|!r.1&&r.2.iter().any(|d|d.1)),st(0,0),st(0,1),st(0,2),st(0,3),any(&|r|r.2.iter().any(|d|d.3.contains(&0))),st(1,0),st(1,1),st(1,2),st(1,3),rows.iter().map(|r|r.2.len()).sum::<usize>());}
