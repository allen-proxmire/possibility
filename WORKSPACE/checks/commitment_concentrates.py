"""Exchange 97. A commitment that settles one distinction and concentrates another relationship.
GPT's example, checked.  Run: python3 -I commitment_concentrates.py"""
import numpy as np
def rel(c):
    p = np.array(c, float) ** 2; p = p / p.sum(); p = p[p > 1e-15]
    return float(-(p * np.log2(p)).sum())
c = np.sqrt([0.9, 0.05, 0.05])
print("joint pattern: sqrt(0.9)|00> + sqrt(0.05)|11> + sqrt(0.05)|22>")
print("relationship between the two things (same borrowed measure as before), before:", round(rel(c), 3))
p0 = c[0] ** 2; p12 = c[1] ** 2 + c[2] ** 2
a0, a12 = rel([c[0]]), rel([c[1], c[2]])
print(f"local question: route 0, or one of routes 1 and 2 (survivors' relationship left intact)")
print(f"  answer 'route 0'      odds {p0:.2f}: afterwards {a0:.3f}")
print(f"  answer 'route 1 or 2' odds {p12:.2f}: afterwards {a12:.3f}")
print("  average afterwards:", round(p0 * a0 + p12 * a12, 3))
print("each thing's own pattern (odds over its three routes):")
print("  before:", (c ** 2).round(3), "; after 'route 0': [1, 0, 0] ; after 'route 1 or 2': [0, 0.5, 0.5]")
print("a complete local question (which of the three routes): afterwards 0 in every case")
