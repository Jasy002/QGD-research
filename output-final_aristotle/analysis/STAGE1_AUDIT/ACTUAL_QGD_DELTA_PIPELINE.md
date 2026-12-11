# ACTUAL_QGD_DELTA_PIPELINE.md — the pipeline as implemented (not as described)

Everything below comes from the code and was cross-checked by execution. Code locations are relative to the repository root.
Tags:
* **IMPLEMENTED**: present in the code and confirmed by rerun or independent re-implementation in this audit.
* **DOCUMENTED BUT NOT VERIFIED**: stated in a document; the audit could not confirm it.
* **MISSING**: required by the abstract or the brief but absent.
* **AMBIGUOUS**: implemented, but the abstract's wording does not match the implementation.

Notation: molecule x; heavy-atom set V(x) with n = |V|; bond set E(x); level ℓ = GFN2-xTB (primary). All energies are
atomisation energies (AE) in kcal/mol.

---

### 1. Molecular input — IMPLEMENTED
* Source: `analysis/E0/data/qm9_molecules.csv` (133,055 molecules). Built in E0 from the MultiXC-QM9 `molecules_qm9.csv`
  (DTU/figshare 20936530) inner-joined with QM9-G4(MP2) (figshare 7951892) on the QM9 index. The audit rebuilt it from
  the public raw files: md5 matches, 0 rows dropped, `ref_AE` identical, `b_GFN2-xTB` within 6e-5 (`results/a0_data_provenance.json`).
* The QGD-Δ input for a molecule is its **SMILES string** (column `can`, the RDKit canonical SMILES). It is a 2-D graph:
  no 3-D geometry, conformer or stereochemistry information enters the quantum representation. 386 molecules share a
  canonical SMILES with at least one other molecule and therefore receive identical QGD features.

### 2. Molecular graph construction — IMPLEMENTED (`qgd.py: mol_graph`)
`Chem.MolFromSmiles`. Nodes are heavy atoms (Z > 1). Hydrogens are folded into each node's attached-H count
(`GetTotalNumHs(includeNeighbors=True)`). Edges are RDKit bonds, weighted by `GetBondTypeAsDouble()` ∈ {1, 1.5, 2, 3}, with
aromatic = 1.5.

### 3. Atom selection — IMPLEMENTED
All heavy atoms (C, N, O, F in QM9). No atoms are pruned.

### 4. Heavy-atom mapping — IMPLEMENTED
The heavy atoms are ordered by RDKit atom index, and heavy atom number t is mapped to qubit t.

### 5. Qubit assignment — IMPLEMENTED
**One qubit per heavy atom**, confirmed for all 64,315 molecules that received features (`nq == heavy`, `a6`). On QM9, n runs
from 1 to 9 (9 for 82 % of the featurised molecules). X1 needs 8–14 qubits, but X1 is not part of the submitted abstract.

### 6. Initial state — IMPLEMENTED
|0…0⟩ (all n_u = 0).

### 7. Hamiltonian / dynamics definition — IMPLEMENTED (`qgd.py: params, hamiltonian`)
H(x) = (Ω/2) Σ_u X_u − Σ_u δ_u n_u + U Σ_{(u,v)∈E} w_uv n_u n_v, with n_u = (1 − Z_u)/2 and
δ_u = δ_{el(u)} + η·h_u, where δ_C = 0, δ_N = 0.5, δ_O = 1.0, δ_F = 1.5, η = 0.25, Ω = 1, U = 1 (dimensionless).
Whether these constants were "fixed a priori, not tuned" (the protocol's words) is **DOCUMENTED BUT NOT VERIFIED**: the code
contains no tuning loop over them, but the order of the commits cannot be checked.

### 8. Interaction structure — IMPLEMENTED
Ising-type n_u n_v couplings only on chemical bonds, weighted by bond order. There is no long-range coupling and no
hopping term. The only off-diagonal term is the uniform transverse drive Ω X_u.

### 9. Evolution procedure — IMPLEMENTED (`qgd.py: probs_exact`)
Exact classical simulation of |ψ(t)⟩ = e^{−iHt}|0⟩:
* n ≤ 10: dense `numpy.linalg.eigh` of the 2^n × 2^n Hamiltonian, complex128;
* n > 10: `scipy.sparse.linalg.expm_multiply`.

The audit re-implemented this independently (Kronecker-product Paulis + `scipy.linalg.expm`) for 12 random molecules and
found agreement to ≤ 1.8e-15; the stored float32 features agree to ≤ 3e-8 (`a6`). No Trotterisation, circuit or Qiskit is
involved.

### 10. Time points — IMPLEMENTED
T = 8 times, t ∈ {0.5, 1.0, …, 4.0}.

### 11. Measurement procedure — IMPLEMENTED
Primary model: **exact Born probabilities** over all 2^n bitstrings in the Z basis (no sampling). Finite-shot variant:
multinomial sampling of S bitstrings per time point, with S = 1,000 in abstract claim 17 (`sample_probs`). Only molecules
in training or in an edge (13,974) receive sampled features; calibration molecules outside edges keep ideal features,
which affects only the 2B envelope.

### 12. Feature extraction — IMPLEMENTED (`features_from_probs`)
Per time point, 18 numbers: P_t(N = k) for k = 0…9 (N = Σ n_u), element-mean ⟨n_u⟩ for C/N/O/F (0 if the element is absent),
and bond-order-mean ⟨n_u n_v⟩ for w = 1/1.5/2/3 (0 if absent). This gives φ_Q(x) ∈ ℝ^144, stored as float32.

### 13. Pair representation — AMBIGUOUS
**There is no pair representation.** The learning is per molecule: the model predicts a per-molecule error g(x), and a pair
(i, k) enters only through the difference g(x_i) − g(x_k) inside the decision layer. The scale model for the pairs uses
the 10 frozen classical pair descriptors (Tanimoto, heavy-atom count, Δrings, …), not the quantum features. The abstract's
"quantum dynamics … to derive molecular-pair representations" and "predict GFN2-xTB error … for each isomer pair"
therefore describe the implementation only loosely.

### 14. Δ-target construction — IMPLEMENTED (`s1_qm9.py: correct`)
b_ℓ(x) = AE_ℓ(x) − AE_ref(x), where AE_ℓ = −E_MultiXC[eV] × 23.0605 and AE_ref = (AE_G4MP2,0K + 0.9854·ZPE) × 627.5095. So the
reference is a G4(MP2) **electronic** atomisation energy (0 K value with the scaled ZPE removed).
Target: y(x) = r_ℓ(x) = b_ℓ(x) − c_ℓᵀ z(x), where z = (nC, nH, nN, nO, nF, b1, b2, b3, ba, rings) and c_ℓ is fitted by least
squares on **TRAIN molecules only**. For GFN2-xTB the raw error has mean 586 kcal/mol and SD 65 kcal/mol, because
GFN2-xTB atomisation energies carry large per-atom offsets. The linear correction removes these offsets, and they cancel
exactly within isomer pairs.

### 15. Train/calibration/test split — IMPLEMENTED (frozen S1)
Formula-level: `sha256("20260928|S1|<formula>")[0] mod 8` → TRAIN (< 2) / CAL (< 5) / TEST. The resulting portions have
TRAIN 127 formulas / 34,610 molecules, CAL 219 / 52,532, TEST 271 / 45,913. Graphs (rule P1): for each formula with ≥ 5
molecules, up to 10 random anchors (formula-seeded RNG), each paired with its most Morgan-2-Tanimoto-similar isomer
(different canonical SMILES). Pairs are de-duplicated, and graphs with fewer than 2 edges are dropped. The result is
CAL 143 graphs / 1,197 pairs and TEST **181 graphs / 1,534 pairs** (independently recounted, `a1`).
Δ-model training set: a random 8,000-molecule subsample of the TRAIN molecules (seed 20260929). Kernel hyper-parameters
are chosen by 5 formula-grouped CV folds over that subsample.

### 16. Model training — IMPLEMENTED (`krr.py`, `qml_main.py`)
Kernel ridge regression with k(x, x′) = exp(−γ‖φ̃(x) − φ̃(x′)‖²), where φ̃ is standardised with subsample statistics and
γ = m / median‖Δφ̃‖². The grid is m ∈ {0.25, 0.5, 1, 2, 4}, λ ∈ {1e-3, 1e-2, 1e-1, 1}. Q1 selected (m, λ) = (0.25, 0.01) at every
level; **m = 0.25 is the edge of the grid** (deviation D2, explored post hoc). Training uses no quantum resource. It is
classical KRR on classically simulated features.

### 17. Prediction — IMPLEMENTED
g_Q(x) for every molecule in the 64,315-molecule universe (subsample, all CAL molecules, and all TRAIN/CAL/TEST edge
molecules). TRAIN-edge molecules, which are used only by the scale model, get 5-fold formula-grouped cross-fitted
predictions.

### 18. Conformal calibration — IMPLEMENTED (frozen S1 `evaluate`)
Corrected per-molecule error: r̃(x) = r_ℓ(x) − g_Q(x). For an edge e = (i, k):
* differential residual s_e = |r̃_i − r̃_k|;
* scale σ_e = exp(θᵀψ_e), with θ fitted by least squares of log(s_e + 0.1) on TRAIN P1 edges;
* normalised score ρ_e = s_e/σ_e; graph score R_G = max_{e∈G} ρ_e.

Quantile: q̂ = the ⌈(n_cal + 1)(1 − α)⌉-th smallest R_G over the n_cal = 143 CAL graphs, with α = 0.05 (rank 137). For Q1
at GFN2-xTB, q̂ = 6.639.

### 19. Certification rule — IMPLEMENTED
d̂_e = [AE_ℓ(i) − AE_ℓ(k)] − c_ℓᵀ[z(i) − z(k)] − [g_Q(i) − g_Q(k)]. Pair e is certified iff |d̂_e| > q̂·σ_e; otherwise it is referred
to G4(MP2). A certificate is judged wrong iff sign(d̂_e) ≠ sign(d_ref,e) or d_ref,e = 0.
The code computes d̂ as d_ref + (r̃_i − r̃_k). This is algebraically identical to the expression above, which uses no
reference (checked numerically to 5e-13, `a2`). The frozen "reference-permutation invariance" leakage check is
tautological, since `cert` never reads `dref`; the substantive no-leakage argument is the identity above.

### 20. Final certificate count — IMPLEMENTED
GFN2-xTB, TEST: **Q1 352 certified, 0 wrong**, graph coverage 0.961 (174/181). Reproduced by the clean-clone rerun and by
the independent decision layer (`a2`).

---

## Summary of step tags

| Step | Tag | Step | Tag |
|---|---|---|---|
| 1 input | IMPLEMENTED | 11 measurement | IMPLEMENTED (exact; shots only in a variant) |
| 2 graph | IMPLEMENTED | 12 features | IMPLEMENTED |
| 3 atom selection | IMPLEMENTED | 13 pair representation | **AMBIGUOUS** (per-molecule model; the pair enters by differencing) |
| 4 mapping | IMPLEMENTED | 14 Δ-target | IMPLEMENTED (bond-corrected per-molecule AE error) |
| 5 qubits | IMPLEMENTED | 15 split | IMPLEMENTED |
| 6 initial state | IMPLEMENTED | 16 training | IMPLEMENTED (grid-edge hyper-parameter) |
| 7 Hamiltonian | IMPLEMENTED; "fixed a priori" NOT VERIFIED | 17 prediction | IMPLEMENTED |
| 8 interactions | IMPLEMENTED | 18 conformal | IMPLEMENTED |
| 9 evolution | IMPLEMENTED (classical exact simulation) | 19 certification | IMPLEMENTED |
| 10 times | IMPLEMENTED | 20 count | IMPLEMENTED (352/0 reproduced) |

Missing relative to the brief: Qiskit and any circuit-level implementation; a noise model in the primary result (by design);
a seeded finite-shot sampler; an environment lock file (scikit-learn is missing from `requirements.txt`); and a verifiable
pre-registration timestamp.
