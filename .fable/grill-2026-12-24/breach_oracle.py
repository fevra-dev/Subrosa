"""Is any breach deadline later than the law's? (ADR-0012, third review.) An oracle that shares no date arithmetic with
the tool: it counts calendar days on every time zone of the regulator's country, from the system's zone.tab.
Run: DAYS=60-90 python3 .fable/grill-2026-12-24/breach_oracle.py . Asia/Tokyo zone [nolaw]
DAYS are days of 2027 (0-365; a month takes about a minute). Modes: zone, offset, utc.
Control: `nolaw` removes the regulator's zones, and must find late dates."""
import sys, datetime as dt, json, bisect
root, reader, mode = sys.argv[1:4]; nolaw = "nolaw" in sys.argv[4:]
sys.path.insert(0, root + "/tools")
import subrosa as s
from zoneinfo import ZoneInfo
UTC = dt.timezone.utc
if nolaw:
    due_at = s.due_at
    s.due_at = lambda start, hours, zones=(): due_at(start, hours)
T0, T1 = dt.datetime(2026, 10, 1, tzinfo=UTC), dt.datetime(2028, 8, 1, tzinfo=UTC)

class Z:
    """Offsets of a zone from a 15-minute scan of tzdata (no zoneinfo arithmetic used)."""
    def __init__(self, key):
        z = ZoneInfo(key); self.key = key
        self.t, self.o = [T0], [z.utcoffset(T0)]
        u = T0
        while u < T1:
            u += dt.timedelta(minutes=15)
            off = u.astimezone(z).utcoffset()
            if off != self.o[-1]:
                self.t.append(u); self.o.append(off)
        self.offs = set(self.o)
    def off(self, u):
        return self.o[bisect.bisect_right(self.t, u) - 1]
    def wall(self, u):
        return (u + self.off(u)).replace(tzinfo=None)
    def to_utc(self, wall):
        ok = [u for o in self.offs for u in [(wall - o).replace(tzinfo=UTC)] if self.wall(u) == wall]
        if ok:
            return min(ok)
        # a wall time the clocks skip: the law's reading is the jump itself
        for i, t in enumerate(self.t[1:], 1):
            if self.wall(t - dt.timedelta(minutes=1)) < wall < self.wall(t) + dt.timedelta(minutes=1):
                return t
        raise AssertionError((self.key, wall))
    def sig(self):
        return tuple(zip(self.t[1:], self.o[1:])), self.o[0]

tab = {}
for line in open("/usr/share/zoneinfo/zone.tab"):
    if not line.startswith("#"):
        cc, _, z = line.split("\t")[:3]
        tab.setdefault(cc.lower(), []).append(z.strip())
import os
DROP = set(filter(None, os.environ.get("DROP", "").split(",")))
EU = "at be bg hr cy cz dk ee fi fr de gr hu ie it lv lt lu mt nl pl pt ro sk si es se".split()
_cache = {}
def country_zones(regime):
    p = "gb" if regime == "eu-gdpr-uk/uk" else regime.split("-")[0]
    ccs = EU if p == "eu" else ["gb"] if p == "uk" else [p]
    if p not in _cache:
        groups = {}
        for cc in ccs:
            for key in tab[cc]:
                z = Z(key); groups.setdefault(z.sig(), z) if not (key in DROP) else None
        _cache[p] = list(groups.values())
    return _cache[p]

def reading(u, hours, zones):
    r = [u + dt.timedelta(hours=hours)]
    if hours and hours % 24 == 0:
        r += [z.to_utc(z.wall(u) + dt.timedelta(days=hours // 24)) for z in zones]
    return min(r)

recs = s.load_records(); sch = s.load_schema()
REG = ["cn-pipl", "eu-gdpr-uk", "eu-gdpr-uk/uk", "jp-appi", "br-lgpd", "in-dpdpa", "my-pdpa", "us-breach/vt",
       "us-breach/ca", "us-breach/co", "us-breach/ct", "us-breach/al", "us-breach/de", "us-breach/tx"]
OV = {"eu-dora", "eu-nis2", "us-glba", "us-hipaa"}
rz = Z(reader)
byreg = {}; late = {"law": 0, "full": 0}; n = 0; refused = 0; ex = []; hours_seen = set()
A, B = map(int, os.environ["DAYS"].split("-"))
for day in range(A, B):
    d = dt.date(2027, 1, 1) + dt.timedelta(days=day)
    for hr in range(24):
        naive = dt.datetime(d.year, d.month, d.day, hr)
        try:
            w = s.at_place(naive, ZoneInfo(reader))
        except ValueError:
            refused += 1; continue
        if mode == "offset":
            w = w.astimezone(dt.timezone(w.utcoffset()))
        elif mode == "utc":
            w = w.astimezone(UTC)
        rep = s.breach_report(recs, sch, dt.date(2026, 12, 24), set(REG), set(), OV, w)
        u = w.astimezone(UTC)
        dated = {(r["regime"], f'{r["audience"]}:{r["stage"]}' + (f'@{r["entity"]}' if r.get("entity") else "")): r
                 for r in rep["rows"] if "due_utc" in r}
        memo = {}
        def law(regime, key, full):
            if (regime, key, full) not in memo:
                r = dated[(regime, key)]
                zones = country_zones(regime) + ([rz] if full else [])
                if r.get("chained"):
                    ref = r["after"] if ":" in r["after"] else f'{r["audience"]}:{r["after"]}'
                    base = law(regime, ref, full)
                else:
                    base = u
                memo[(regime, key, full)] = reading(base, r["hours"], zones)
            return memo[(regime, key, full)]
        for (regime, key), r in dated.items():
            got = dt.datetime.fromisoformat(r["due_utc"]); n += 1; hours_seen.add((r["hours"], bool(r.get("chained"))))
            for kind, full in (("law", False), ("full", True)):
                want = law(regime, key, full)
                if got > want:
                    late[kind] += 1
                    byreg[(kind, regime, key)] = byreg.get((kind, regime, key), 0) + 1
                    if len(ex) < 6: ex.append((kind, naive.isoformat(), regime, key, r["hours"], str(got), str(want)))
print(json.dumps({"reader": reader, "mode": mode, "nolaw": nolaw, "rows": n, "refused_gap_hours": refused,
                  "late": late, "by": {"|".join(k): v for k, v in byreg.items()}, "examples": ex, "hours": sorted(hours_seen),
                  "groups": {k: [z.key for z in v] for k, v in _cache.items()}}))
