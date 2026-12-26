"""Experimento 7 (vistas de treino centradas em +30), analise escrita antes dos dados. uso: python src/exp7.py [--fechamento] [--precisao]
Margem de 10 graus: dois treinos com o mesmo centro (A e B) ja diferem 8,7 graus, e o bootstrap nao inclui a variacao entre treinos.
Quanto gira o eixo da parte fixa f quando o centro das vistas de treino gira 30 graus? 0 = presa ao mundo; 30 = presa a vista de treino. Bootstrap pareado de objetos, posicoes e poses."""
import sys, numpy as np; fech, prec = "--fechamento" in sys.argv, "--precisao" in sys.argv; sys.argv = ["x"]
from experimentos import *
np.seterr(all="ignore"); A7 = [30, 0, 15, 45, 60]
def gira(a, b): return float(np.degrees(np.angle(a*np.conj(b)))/2)
M = {"A": (carrega(v42, A5, fech), A5), "B": (carrega(v43, A5, fech), A5)}
if prec: M.update({n: (carrega(lambda o, d=d: f"runs/{d}/{o}", A5, fech), A5) for n, d in (("comprida", "exp3_comprida"), ("redonda", "exp3_redonda"), ("duas", "exp4_duas"))})
else: M["centro30"] = (carrega(lambda o: f"runs/exp7_centro30/{o}", A7, fech), A7)
def med(D, os_, angs): return fg([tens(m) for m in D], os_, angs)
P0 = {n: med([m[o] for o in objs], objs, a) for n, (m, a) in M.items()}; r = np.random.default_rng(0); B = {n: [] for n in M}
for _ in range(1000):
    os_ = r.choice(objs, 10); I = [(r.integers(9, size=9)[:, None], r.integers(16, size=(9, 16))) for _ in os_]
    for n, (m, a) in M.items(): B[n].append(med([m[o][:, i, j] for o, (i, j) in zip(os_, I)], os_, a))
B = {n: np.array(b) for n, b in B.items()}
for n in M: f, g = P0[n]; print(n, f"| g linha {g.real:.2f} {q(B[n][:, 1].real)} | g de lado {g.imag:.2f} {q(B[n][:, 1].imag)} | |f| {abs(f):.2f} {q(abs(B[n][:, 0]))} | eixo f {np.degrees(np.angle(f))/2:.0f}")
def giro_f(a, b):
    p = gira(P0[a][0], P0[b][0]); d = np.degrees(np.angle(B[a][:, 0]*np.conj(B[b][:, 0])))/2; d = p+(d-p+90) % 180-90; ic = np.percentile(d, [2.5, 97.5]); return p, ic
def classe(ic):
    if ic[0] < -20 or ic[1] > 50: return "inconclusivo"
    acima, abaixo = ic[0] > 10, ic[1] < 20; return "entre os dois" if acima and abaixo else "preso a vista de treino" if acima else "preso ao mundo" if abaixo else "inconclusivo"
if prec:
    for a, b in (("B", "A"), ("comprida", "A"), ("comprida", "B"), ("redonda", "A"), ("redonda", "B"), ("duas", "A"), ("duas", "B")): p, ic = giro_f(a, b); print(f"NULO {a} contra {b}: {p:.1f} {ic.round(1).tolist()} -> {classe(ic)}")
else:
    C = []
    for b in ("A", "B"): p, ic = giro_f("centro30", b); C.append(classe(ic)); print(f"giro do eixo de f, centro30 contra {b}: {p:.1f} {ic.round(1).tolist()} -> {C[-1]}")
    print("CRITERIO:", C[0] if C[0] == C[1] else "inconclusivo (as duas comparacoes divergem)")
