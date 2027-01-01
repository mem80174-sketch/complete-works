# helper formatting for the report generator
import json, os
W = os.path.dirname(os.path.abspath(__file__))
def J(n): return json.load(open(f"{W}/ck/{n}.json"))
def pc(x, d=1): return "-" if x is None else f"{x*100:.{d}f}%"
def num(x, d=1): return "-" if x is None else f"{x:,.{d}f}"
def table(head, rows):
    return "| " + " | ".join(head) + " |\n|" + "|".join("---" for _ in head) + "|\n" + "\n".join("| " + " | ".join(str(c) for c in r) + " |" for r in rows) + "\n"
