# Moves each weight up and down by 5 points (then rescales so the weights sum to 1.0)
# and records the top three companies under each buyer profile.
import runpy, os, contextlib, io, copy, itertools
os.chdir(os.path.join(os.path.dirname(__file__), ".."))
with contextlib.redirect_stdout(io.StringIO()):
    g = runpy.run_path("ma_engine.py")
df, score_targets, scenarios = g["df"], g["score_targets"], g["scenarios"]

def perturb(w, measure, delta):
    v = dict(w); v[measure] = max(0.0, v[measure] + delta)
    total = sum(v.values())
    return {k: x / total for k, x in v.items()}

results = []
for profile, base in scenarios.items():
    for measure in base:
        for delta in (-0.05, 0.05):
            w = perturb(base, measure, delta)
            ranked = score_targets(df, w).sort_values("Target_Score", ascending=False)
            top = list(ranked["Name"].head(3))
            results.append((profile, measure, delta, top))

print("Scenarios tested:", len(results))
nv = sum(1 for r in results if r[3][0].startswith("NVIDIA"))
al = sum(1 for r in results if len(r[3]) > 1 and r[3][1].startswith("Alphabet"))
print(f"NVIDIA first in {nv} of {len(results)} scenarios")
print(f"Alphabet second in {al} of {len(results)} scenarios")
print("\nScenarios where the top two change:")
for profile, measure, delta, top in results:
    if not (top[0].startswith("NVIDIA") and top[1].startswith("Alphabet")):
        print(f"  {profile}, {measure} {delta:+.2f}: {', '.join(top)}")
