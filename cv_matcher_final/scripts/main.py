import os, json, re
from pathlib import Path

root = Path(__file__).parent.parent
inp = root / "sample_inputs"
out = root / "outputs"
out.mkdir(exist_ok=True)

def read(p): return p.read_text(encoding="utf8").strip()
def tok(t): return re.findall(r"[a-zA-Z0-9]+", t.lower())
def score(jd, cv):
    jd_kw = set(tok(jd))
    cv_kw = set(tok(cv))
    m = len(jd_kw & cv_kw)
    s = int(100 * m / len(jd_kw))
    if s > 70: v = "strong match"
    elif s > 40: v = "possible match"
    else: v = "not a match"
    return {"match_score": s, "summary": f"Matches {m} JD keywords.", "verdict": v}

def main():
    jd = read(inp / "jd.txt")
    for i in range(1,4):
        cv = read(inp / f"cv{i}.txt")
        r = score(jd, cv)
        (out / f"cv{i}.json").write_text(json.dumps(r, ensure_ascii=False, indent=2), encoding="utf8")
        print(f"CV {i}: {r['verdict']} ({r['match_score']})")

if __name__ == "__main__": main()
