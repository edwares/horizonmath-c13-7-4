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
`9a81e2842e9d141c0e2b2d45577a2ddfc19e0647848acc76508fd3795f6d0e06`. The original closure (SHA-256 `eff0091033f5f8ccbca949ed5fad81c544721317a90404f3ba209916b0756977`) is preserved separately.
Four historical verification-record directories were missing; fresh complete
replay records resolve that packaging defect. The full archive SHA-256 is
`0a928cb3ec80fca61e3453257adc566d82b33d40885d548e609cc36e4307f214`. All proof replays used pinned VeriPB
0.3a0 and `--requireUnsat`; wheel SHA-256 is
`3844f3b416c870f6ef96fc737125e4ec97b6cfd1c4d1726a2bc158626c77b369`.

See the [detailed formal certification report](../../docs/CLASS67_FORMAL_CERTIFICATION_V0.1.0.md)
and the local `checkpoint.manifest.json` for recovery and verification evidence.
