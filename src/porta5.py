"""Porta de entrada do experimento 5: lata e butter em 0 e +-30 graus com pelo menos 100 de 144 fechamentos validos."""
import sys; from resumir import ler
ok = True
for o in ("alphabet_soup", "butter"):
    R = ler(f"runs/exp5_smolvla/{o}", atual=True)
    for a in (0, 30, -30): L = [x for x in R if x["angulo"] == a]; n = sum(x["ok"] for x in L); ok &= n >= 100; print("porta", o, a, "validos", n, "de", len(L), "pegou", sum(x["pegou"] for x in L), flush=True)
sys.exit(not ok)
