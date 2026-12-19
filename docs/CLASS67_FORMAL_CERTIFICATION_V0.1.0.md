# Class 67 — formal certification (recovered checkpoint)

Original checkpoint: 2026-08-20. Independent recovery/replay: 2026-12-19.

**VERIFIED_UNSAT_CLASS_67.** This eliminates the audited link class 67, not
the entire covering-number problem.

## Exact coverage

| Method | Verified instances |
|---|---:|
| Candidate-orbit root-LP Farkas | 42 |
| Retained candidate orbits | 48 |
| Exact minimum-set orbits | 130 |
| Direct root-LP Farkas (profiles) | 841 |
| Integral pair cuts then root-LP Farkas | 242 |
| Exact split-tree Farkas | 17 |
| Total verified profile proofs | 1,100 |

The 90 candidate four-set orbits are covered without gaps. Re-expansion of
the 48 retained orbits accounts for all 130 exact minimum sets and all 1,100
degree profiles; the archived closure binds each proof and verification
manifest and exactly covers profile indices 0 through 1099.

The fresh class-level closure SHA-256 is
`9a81e2842e9d141c0e2b2d45577a2ddfc19e0647848acc76508fd3795f6d0e06`. The original closure SHA-256 is
`eff0091033f5f8ccbca949ed5fad81c544721317a90404f3ba209916b0756977`; both are preserved. The full archive SHA-256 is
`0a928cb3ec80fca61e3453257adc566d82b33d40885d548e609cc36e4307f214`. All proof replays used pinned VeriPB
0.3a0 and `--requireUnsat`; wheel SHA-256 is
`3844f3b416c870f6ef96fc737125e4ec97b6cfd1c4d1726a2bc158626c77b369`.

## Recovery and independent validation

The archive existed outside the linked Git repository, so no new solver
campaign was needed. The original archive was reconstructed by concatenating
its two saved parts without modification. Both part hashes, the complete ZIP
hash, the verifier wheel fingerprint, and the 8,391 inventoried archive
members were checked. The labeled link hash, complete automorphism-group hash,
and candidate-orbit partition hash were matched to the repository census.
An independent row-construction audit matched all 90 candidate OPBs, and a
separate exact audit passed all 42 root Farkas certificates. The pinned
VeriPB wheel freshly accepted all 42 root and 1,100 profile formula/proof
pairs; no solver-only status is considered a certificate.

The original closure audit could not be replayed byte-for-byte because four
historical profile verification-record directories (309, 808, 809, 810)
referenced in the old closure were not included in the ZIP. Those four
formulas and proofs were present, and all four passed fresh verification.
The complete fresh verification manifests were used to rerun the archived
class-level auditor. Its new closure independently reconstructs every exact
minimum set and degree profile, rebuilds all corrected OPBs, matches proof
and verifier hashes, and exactly covers all required indices. All mathematical
coverage fields agree with the original closure. Memoization of two pure PB
lookup helpers sped up the archived auditor; no formula or audit rule changed.

The 17 residual split proofs use the following trees:
 
| Profile index | Pair cuts | Nodes | Leaves |
|---:|---:|---:|---:|
| 28 | 3 | 257 | 129 |
| 29 | 1 | 285 | 143 |
| 31 | 0 | 275 | 138 |
| 34 | 1 | 251 | 126 |
| 302 | 7 | 45 | 23 |
| 303 | 2 | 225 | 113 |
| 304 | 1 | 237 | 119 |
| 305 | 1 | 215 | 108 |
| 306 | 0 | 233 | 117 |
| 307 | 4 | 51 | 26 |
| 308 | 3 | 249 | 125 |
| 309 | 0 | 215 | 108 |
| 806 | 1 | 31 | 16 |
| 807 | 0 | 155 | 78 |
| 808 | 0 | 183 | 92 |
| 809 | 2 | 179 | 90 |
| 810 | 0 | 183 | 92 |

The archival source snapshot is preserved inside the checkpoint rather than
overwriting the evolving main-branch proof engine. The recovery replay
reference and checksums are in
[`results/class67-formal-certification-v0.1.0/`](../results/class67-formal-certification-v0.1.0/).

The original archive is immutable. The fresh replay evidence archive is
`C13_class67_reverification_2026-12-19.zip` (SHA-256 `f29321e55418a9082fe6df759c8ae390c12c58d6b5bf7fda9be949c7e86b238e`).
Extract the original archive as `extracted/` and the replay archive beside
it. Arrange `extracted/proof-work/class67` to point at
`extracted/class67`. The fresh replay archive contains `fresh_closure.py`,
the fresh verification manifests and logs, exact audits and the new closure.
Run the driver after removing or choosing a new output path for the generated
closure. It uses the archived proof source and fresh records in their
original source order.

## Claim boundary

Only class 67 is established by this checkpoint. The global covering number
`C(13,7,4)=30` is not established by it.
