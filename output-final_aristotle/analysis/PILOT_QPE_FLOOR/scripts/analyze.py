"""Decision-level analysis of the computed pilot (Track A) and the published SSE17 set (Track B).

All thresholds below were fixed BEFORE looking at any computed decision outcome
(they are copied from PILOT_PROTOCOL.md, section 'pre-registered settings').
"""
import json, os, math, glob, csv
import numpy as np
from scipy.stats import beta
import states as ST

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "..", "results")
H2K = 627.509474  # kcal/mol per hartree

# ------------------------------------------------------------------ pre-registered settings
COVERAGE = 0.90          # calibration quantile for error floors (leave-one-out, split-conformal rule)
EPS_CHEM = 1.0           # uniform QPE target precision per energy (kcal/mol) ~ 1.6 mHa
EPS0 = 8.0               # adaptive QPE initial precision per energy (kcal/mol)
EPS_MIN = 0.1            # adaptive QPE finest precision per energy (kcal/mol)
DELTA = 0.05             # total failure probability budget of a QPE decision
LADDER = ["HF", "MP2", "CCSD(T)", "NEVPT2_C"]   # budgeted classical ladder (cheap -> expensive)
QUANTUM = "CASSCF_Q"     # what ideal QPE returns: exact ground energy of the k_Q active space
KC1_THRESHOLD = 0.05     # kill condition 1


def cp_interval(k, n, a=0.05):
    lo = 0.0 if k == 0 else beta.ppf(a / 2, k, n - k + 1)
    hi = 1.0 if k == n else beta.ppf(1 - a / 2, k + 1, n - k)
    return lo, hi


def cp_upper_one_sided(k, n, a=0.05):
    return 1.0 if k == n else beta.ppf(1 - a, k + 1, n - k)


def conformal_floor(abs_errs, coverage=COVERAGE):
    """Split-conformal quantile: the ceil((n+1)*coverage)-th smallest |error|; inf if not enough data."""
    e = np.sort(np.asarray([x for x in abs_errs if x is not None and np.isfinite(x)]))
    n = len(e)
    if n and coverage >= 1.0:  # protocol variant '1.00 (max error)': largest calibration error
        return float(e[-1])
    k = math.ceil((n + 1) * coverage)
    if n == 0 or k > n:
        return math.inf
    return float(e[k - 1])


def load_states():
    out = {}
    for f in glob.glob(os.path.join(RES, "states", "*.json")):
        d = json.load(open(f))
        out[d["name"]] = d
    return out


def decision_table(S):
    rows = []
    for did, a, b, cat, desc in ST.DECISIONS:
        if a not in S or b not in S:
            continue
        A, B = S[a], S[b]
        r = dict(id=did, A=a, B=b, category=cat, desc=desc, delta={}, cost={})
        for m in set(A["E"]) | set(B["E"]):
            ea, eb = A["E"].get(m), B["E"].get(m)
            if ea is None or eb is None:
                continue
            r["delta"][m] = (ea - eb) * H2K
            ta, tb = A["T"].get(m, 0.0), B["T"].get(m, 0.0)
            r["cost"][m] = ta + tb
        r["truth"] = r["delta"]["FCI"]
        r["kq"] = (A["CASSCF_Q_k"], B["CASSCF_Q_k"])
        r["kc"] = (A["cas_c"][1], B["cas_c"][1])
        r["single_ref"] = A["single_ref"] and B["single_ref"]
        r["weights"] = (A["casQ_leaddet_weights"][0], B["casQ_leaddet_weights"][0])
        rows.append(r)
    return rows


def errors(rows, m):
    return {r["id"]: (r["delta"][m] - r["truth"]) if m in r["delta"] else None for r in rows}


def loo_floor(rows, m, did, coverage=COVERAGE):
    err = errors(rows, m)
    return conformal_floor([abs(v) for k, v in err.items() if k != did and v is not None], coverage)


def run_classical_ladder(rows, ladder=LADDER, coverage=COVERAGE, tol=0.0):
    out = {}
    for r in rows:
        spent, stop, cert, correct = 0.0, None, False, None
        for m in ladder:
            if m not in r["delta"]:
                continue  # rung not applicable (e.g. open-shell singlet for single-reference methods)
            spent += r["cost"][m]
            b = loo_floor(rows, m, r["id"], coverage)
            if abs(r["delta"][m]) > b + tol:
                stop, cert = m, True
                correct = np.sign(r["delta"][m]) == np.sign(r["truth"])
                break
        out[r["id"]] = dict(stop=stop, certified=cert, correct=correct, cost=spent,
                            cost_ref=r["cost"]["FCI"], cost_top=sum(r["cost"].get(m, 0) for m in ladder))
    return out


def adaptive_qpe_deterministic(delta_q, bq, eps0=EPS0, eps_min=EPS_MIN, tol=0.0):
    """Worst-case analysis: each round returns an energy-difference estimate within +-2*eps of delta_q.
    We use the adversarial estimate delta_hat = delta_q (centre); the certification and floor
    tests use the half-width 2*eps.  Returns (status, rounds, sum_inv_eps, eps_final)."""
    eps, rounds, s = eps0, 0, 0.0
    while True:
        rounds += 1
        s += 1.0 / eps
        hw = 2 * eps
        if abs(delta_q) - hw > bq + tol:
            return "certified", rounds, s, eps
        if abs(delta_q) + hw <= bq + tol:
            return "floor-limited", rounds, s, eps
        if eps / 2 < eps_min:
            return "unresolved-at-eps_min", rounds, s, eps
        eps /= 2


def union_penalty(rounds, delta=DELTA):
    # repetitions needed for per-round failure delta/rounds vs a single round with failure delta
    return math.log(2 * rounds / delta) / math.log(2 / delta)


def run_quantum(rows, qmethod=QUANTUM, coverage=COVERAGE, eps0=EPS0, eps_min=EPS_MIN, tol=0.0):
    out = {}
    for r in rows:
        dq = r["delta"].get(qmethod)
        if dq is None:
            out[r["id"]] = None
            continue
        bq = loo_floor(rows, qmethod, r["id"], coverage)
        st, R, s, ef = adaptive_qpe_deterministic(dq, bq, eps0, eps_min, tol)
        uni_cert = abs(dq) - 2 * EPS_CHEM > bq + tol
        need = (abs(dq) - bq - tol) / 2 if abs(dq) > bq + tol else math.inf
        out[r["id"]] = dict(
            bq=bq, delta_q=dq, status=st, rounds=R, eps_final=ef, eps_required=need,
            correct=(np.sign(dq) == np.sign(r["truth"])) if st == "certified" else None,
            cost_ratio_vs_uniform=(s / (1.0 / EPS_CHEM)) * union_penalty(R),
            cost_ratio_no_penalty=s / (1.0 / EPS_CHEM),
            uniform_certifies=uni_cert,
            uniform_correct=(np.sign(dq) == np.sign(r["truth"])) if uni_cert else None,
            sign_correct_at_infinite_precision=bool(np.sign(dq) == np.sign(r["truth"])),
            model_error=dq - r["truth"])
    return out


def summarise(rows, coverage=COVERAGE, tol=0.0, qmethod=QUANTUM, ladder=LADDER, eps_min=EPS_MIN):
    cl = run_classical_ladder(rows, ladder, coverage, tol)
    qu = run_quantum(rows, qmethod, coverage, EPS0, eps_min, tol)
    n = len(rows)
    first = ladder[0]
    settled_initial = [r["id"] for r in rows if cl[r["id"]]["stop"] == first]
    # decisions where the first rung is not applicable count as 'needing refinement'
    refined = [r["id"] for r in rows if cl[r["id"]]["certified"] and cl[r["id"]]["stop"] != first]
    unresolved = [r["id"] for r in rows if not cl[r["id"]]["certified"]]
    q_cert = [k for k, v in qu.items() if v and v["status"] == "certified"]
    q_only = [k for k in unresolved if qu[k] and qu[k]["status"] == "certified" and qu[k]["correct"]]
    q_only_any = [k for k in unresolved if qu[k] and qu[k]["status"] == "certified"]
    floor_lim = [k for k, v in qu.items() if v and v["status"] == "floor-limited"]
    floor_lim_unres = [k for k in unresolved if qu[k] and qu[k]["status"] != "certified"]
    wrong_classical = [k for k, v in cl.items() if v["certified"] and not v["correct"]]
    wrong_quantum = [k for k, v in qu.items() if v and v["status"] == "certified" and not v["correct"]]
    q_ratios = [qu[k]["cost_ratio_vs_uniform"] for k in q_cert]
    c_ratios = [cl[r["id"]]["cost"] / cl[r["id"]]["cost_ref"] for r in rows]
    res = dict(
        n=n, coverage=coverage, tol=tol, qmethod=qmethod, ladder=ladder,
        frac_settled_initial=(len(settled_initial), n),
        frac_needing_refinement=(len(refined), n),
        frac_unresolved_after_ladder=(len(unresolved), n),
        frac_quantum_certifiable=(len(q_cert), n),
        frac_quantum_only_correct=(len(q_only), n),
        frac_quantum_only_any=(len(q_only_any), n),
        frac_floor_limited=(len(floor_lim), n),
        unresolved_ids=unresolved, quantum_only_ids=q_only, floor_limited_ids=floor_lim,
        unresolved_and_not_quantum_certified=floor_lim_unres,
        wrong_classical=wrong_classical, wrong_quantum=wrong_quantum,
        adaptive_over_uniform_qpe_median=float(np.median(q_ratios)) if q_ratios else None,
        adaptive_over_uniform_qpe_range=(float(min(q_ratios)), float(max(q_ratios))) if q_ratios else None,
        adaptive_classical_over_ref_median=float(np.median(c_ratios)),
        adaptive_classical_over_ref_range=(float(min(c_ratios)), float(max(c_ratios))),
        kc1_upper=cp_upper_one_sided(len(q_only), n),
        classical=cl, quantum=qu)
    return res


def floors_table(rows, coverage=COVERAGE):
    ms = ["HF", "MP2", "CCSD(T)", "CASSCF_C", "NEVPT2_C", "CASSCF_M", "CASSCF_Q", "NEVPT2_Q"]
    out = {}
    for m in ms:
        e = [v for v in errors(rows, m).values() if v is not None]
        if not e:
            continue
        a = np.abs(e)
        out[m] = dict(n=len(e), mae=float(a.mean()), max=float(a.max()), median=float(np.median(a)),
                      floor_q90_all=conformal_floor(a, coverage), mse=float(np.mean(e)),
                      sign_errors=int(sum(1 for r in rows if m in r["delta"] and np.sign(r["delta"][m]) != np.sign(r["truth"]))))
    return out


# ------------------------------------------------------------------ Track B: published SSE17
def load_sse17():
    rows = []
    with open(os.path.join(RES, "sse17_published.csv")) as f:
        lines = [l for l in f if not l.startswith("#")]
    rd = csv.reader(lines)
    hdr = next(rd)
    for r in rd:
        d = dict(zip(hdr, r))
        rows.append(dict(id=d["id"], complex=d["complex"], type=d["type"], ref=float(d["dE_ref"]),
                         err={m: float(d[m]) for m in hdr[4:]}))
    return rows


def sse17_analysis(coverage=COVERAGE, tol=0.0):
    rows = load_sse17()
    methods = list(rows[0]["err"].keys())
    out = {"n": len(rows), "methods": {}}
    for m in methods:
        cert, correct, wrong_sign = 0, 0, 0
        unresolved = []
        for r in rows:
            others = [abs(x["err"][m]) for x in rows if x["id"] != r["id"]]
            b = conformal_floor(others, coverage)
            calc = r["ref"] + r["err"][m]
            if np.sign(calc) != np.sign(r["ref"]):
                wrong_sign += 1
            if abs(calc) > b + tol:
                cert += 1
                correct += int(np.sign(calc) == np.sign(r["ref"]))
            else:
                unresolved.append(r["id"])
        e = np.array([r["err"][m] for r in rows])
        out["methods"][m] = dict(mae=float(np.abs(e).mean()), maxabs=float(np.abs(e).max()), me=float(e.mean()),
                                 floor_q90=conformal_floor(np.abs(e), coverage),
                                 certified=cert, certified_correct=correct, sign_errors=wrong_sign,
                                 unresolved=unresolved)
    out["margins"] = {r["id"]: abs(r["ref"]) for r in rows}
    return out


if __name__ == "__main__":
    S = load_states()
    rows = decision_table(S)
    res = summarise(rows)
    print(json.dumps({k: v for k, v in res.items() if k not in ("classical", "quantum")}, indent=1, default=str))
    print(json.dumps(floors_table(rows), indent=1))
