# Immutable checkpoint artifacts

The source tree is derived from the following audited packages. Historical
bulky corpora and verifier build environments remain in their immutable
packages rather than being duplicated wholesale as ordinary Git source. The
later bounded class-68 checkpoints listed below deliberately check in their
own formulas, exact proofs, manifests, and verification logs for regression.

| Artifact | SHA-256 |
|---|---|
| `HorizonMath_horizonlink_frontend_v0.4.0.zip` | `1eb19f63c94f303e9a275d5c82444cfc34ff3ce47f48f7063361310858dac4de` |
| `HorizonMath_link_catalog_audit_v0.1.0.zip` | `b9541b92e25e27b1e343e46c96daa878945acfa3c8b74eb5753e10c10dd08cdd` |
| `HorizonMath_classification_provenance_audit_v0.1.0.zip` | `aadb502f39908c7ab61e5348bd68e12c939194332385a418fff4f222b77b9aff` |

The separately published class-52 certification is archived at:

- <https://github.com/edwares/class52-formal-certification>
- <https://doi.org/10.5281/zenodo.21660461>

Its complete release archive has SHA-256:

`c4c1ddc812affd9bd05c452855bdfcd614a68906f8bf536fab8bcd4b3123ae56`

The complete class-68 formal-certification checkpoint is:

| Artifact | SHA-256 |
|---|---|
| `C13_class68_formal_checkpoint_2026-08-08.zip` | `62b5c13608a8501e508270bb563bf24c57dda7f0aa8694e7ffc8217eec3dc3fb` |

The archive contains the exact OPB/PBP proof corpus, verification manifests
and logs, audited structural provenance, the proof-generation and closure-audit
source snapshot, and the VeriPB wheel used for final checking. The wheel
SHA-256 is
`3844f3b416c870f6ef96fc737125e4ec97b6cfd1c4d1726a2bc158626c77b369`.
The archive passed a ZIP integrity test before this checkpoint was recorded.

The complete class-63 formal-certification checkpoint is:

| Artifact | SHA-256 |
|---|---|
| `C13_class63_formal_checkpoint_2026-08-08.zip` | `91ea983c43f801802dc225a3491bf7a41397e7eb2686175c55776234f9f207e2` |

It contains the structural/root evidence, refined pair-cut census, all 460
profile proofs and verification records used by the final closure, the proof
source snapshot, and the pinned VeriPB wheel. The archive passed a ZIP
integrity test before this checkpoint was recorded. The class-level closure
manifest has SHA-256
`09be1a62500c132bd5462c8d0ab9d312bbd79e62492ced275e81e2823b346f32`.

The complete class-67 formal-certification checkpoint, recovered from its
original split archive, is:

| Artifact | Bytes | SHA-256 |
|---|---:|---|
| `C13_class67_formal_checkpoint_2026-08-20.zip` | 220036530 | `0a928cb3ec80fca61e3453257adc566d82b33d40885d548e609cc36e4307f214` |
| `C13_class67_formal_checkpoint_2026-08-20.zip.part0` | 150000000 | `934d95754bfeea720d1d70257b7ee2fc3e019382302a3bf8fb8d5ced4b397d2e` |
| `C13_class67_formal_checkpoint_2026-08-20.zip.part1` | 70036530 | `8aab2c456c6f0e845caa470bdddad4bb38fc9bb9074e9b3708d32eee75460458` |

Concatenate the two parts in order without separators. It contains the full
proof corpus, source snapshot, verifier wheel, verification logs, and
`checkpoint.contents.json` (8,391 member hashes). The immutable class-level
original closure SHA-256 is `eff0091033f5f8ccbca949ed5fad81c544721317a90404f3ba209916b0756977`. The December 19
fresh closure has SHA-256 `9a81e2842e9d141c0e2b2d45577a2ddfc19e0647848acc76508fd3795f6d0e06`; it repairs four
missing historical verification-record paths by using complete fresh replay
records. Replay archive: `C13_class67_reverification_2026-12-19.zip`, SHA-256
`f29321e55418a9082fe6df759c8ae390c12c58d6b5bf7fda9be949c7e86b238e`. Recovery and replay are recorded in
`results/class67-formal-certification-v0.1.0/checkpoint.manifest.json`.

The evolving repository also contains deterministic checked-in checkpoints:

| Checkpoint | Integrity artifact | SHA-256 |
|---|---|---|
| Solver-free 68-class structural census | `results/structural-census-v0.1.0/SHA256SUMS` | `86ec09c20b888ceffe88c70c5f4013e5dcddda94e12d55b348a05dfc712a553e` |
| Solver-free three-class pilot screening | `results/pilot-screening-v0.1.0/SHA256SUMS` | `5202b0e664e2ddef7860a488afecad623e7cca42e06d2217d4ea648d4ff9cecb` |
| Class-68 candidate formula corpus | `results/class68-candidate-formulas-v0.1.0/SHA256SUMS` | `013581a5b4a289030194d9d63b21d212be42c637728fd74d330fc55f7af97b1a` |
| Class-68 direct-containment scan | `results/class68-direct-containment-v0.1.0/SHA256SUMS` | `fe14bac9f54439a52eee055952381c26e2075081e7126a873239034699433f81` |
| Class-68 verifier-bound root-LP checkpoint v0.1 | `results/class68-root-lp-v0.1.0/SHA256SUMS` | `33c41b072d5a44bf7520ccea97d71785f61a2f24882f2203ab34b104168a50b9` |
| Class-68 byte-stable root-LP regeneration fingerprint v0.2 | `results/class68-root-lp-v0.2.0/SHA256SUMS` | `c2b1b3cc74784f4377fc877f705816cc5befcfb3c0bca6c782b3ad515438bff2` |
| Class-68 root-LP VeriPB verification checkpoint | `results/class68-root-lp-verification-v0.1.0/SHA256SUMS` | `be3d9f800886ca53b1f9fd9538d329476a7f1a2dd5e235f0be7884a51124aec9` |
| Class-68 formal closure | `results/class68-formal-certification-v0.1.0/SHA256SUMS` | closure manifest `ed2b3532c4e0f337fc3afcad05711135d175c639bd007414c8c638073c3a76d7` |
| Class-67 formal closure | `results/class67-formal-certification-v0.1.0/SHA256SUMS` | fresh closure manifest `9a81e2842e9d141c0e2b2d45577a2ddfc19e0647848acc76508fd3795f6d0e06` |
| Class-63 formal closure | `results/class63-formal-certification-v0.1.0/SHA256SUMS` | closure manifest `09be1a62500c132bd5462c8d0ab9d312bbd79e62492ced275e81e2823b346f32` |

The class-68 verification checkpoint identifies the preserved verifier build
by these additional hashes:

| Verifier provenance input | SHA-256 |
|---|---|
| `veripb-0.3a0-cp312-cp312-linux_x86_64.whl` | `3844f3b416c870f6ef96fc737125e4ec97b6cfd1c4d1726a2bc158626c77b369` |
| `build.provenance.json` | `b829e64b9b6c0872bd6dc2e8cb89702ac8c29ec9c6697637d7d97aa8854d2f99` |

The repository adapts the v0.4.0 package for source control by:

- moving historical phase reports under `docs/pipeline/`;
- incorporating the later audited catalog and literature bridge;
- upgrading the class-52 numbering-source status from `PARTIAL` to `AUDITED`;
- making proof tests regenerate candidate formulas from source rather than
  requiring the complete generated build tree.

Consequently, the repository tree is not asserted to be byte-identical to the
immutable ZIP packages. The ZIP hashes identify the phase/formal checkpoints;
Git commits identify the evolving source tree.
