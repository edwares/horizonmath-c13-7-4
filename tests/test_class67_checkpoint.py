"""Regression for recovered class 67's tracked, hash-bound closure."""
import hashlib
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
CHECKPOINT = ROOT / "results/class67-formal-certification-v0.1.0"


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Class67CheckpointTest(unittest.TestCase):
    def test_coverage_and_archive_reconciliation(self):
        original = read_json(CHECKPOINT / "class67-original-closure.json")
        closure = read_json(CHECKPOINT / "class67-formal-closure.json")
        checkpoint = read_json(CHECKPOINT / "checkpoint.manifest.json")
        replay = read_json(CHECKPOINT / "recovery-replay.summary.json")
        census = read_json(ROOT / "results/structural-census-v0.1.0/classes/class67.structural-census.json")
        self.assertEqual(closure["status"], "VERIFIED_UNSAT_CLASS_67")
        self.assertTrue(closure["coverage_audit"]["all_checks_passed"])
        self.assertEqual(closure["class_index"], 67)
        self.assertTrue(closure["logical_scope"]["class_formally_eliminated"])
        self.assertFalse(closure["logical_scope"]["C_13_7_4_equals_30_claimed"])
        candidates = closure["candidate_orbit_partition"]
        self.assertEqual(candidates["partition_sha256"], census["candidate_minimum_point_sets"]["partition_sha256"])
        self.assertEqual(candidates["orbit_count"], 90)
        pruned = candidates["verified_root_pruned_orbits"]
        retained = candidates["retained_orbits"]
        self.assertEqual((len(pruned), len(retained)), (42, 48))
        self.assertEqual(sorted(pruned + retained), list(range(90)))
        self.assertEqual(closure["exact_minimum_sets"]["orbit_count"], 130)
        cover = closure["profile_cover"]
        indices = [index for source in cover["sources"] for index in source["verified_indices"]]
        self.assertEqual(sorted(indices), list(range(1100)))
        self.assertEqual(cover["verified_profile_count"], 1100)
        self.assertEqual(cover["method_counts"], {
            "DIRECT_ROOT_LP_FARKAS": 841,
            "INTEGRALITY_PAIR_CUTS_THEN_ROOT_LP_FARKAS": 242,
            "ONE_SIDED_PAIR_CG_THEN_EXACT_LP_SPLIT_FARKAS": 17,
        })
        self.assertEqual(len(cover["split_trees"]), 17)
        for key in ("candidate_orbit_partition", "exact_minimum_sets", "logical_scope", "verifier"):
            self.assertEqual(closure[key], original[key])
        for key in ("method_counts", "verified_indices_sha256", "split_trees"):
            self.assertEqual(cover[key], original["profile_cover"][key])
        self.assertEqual(checkpoint["closure_manifest"]["sha256"], sha256(CHECKPOINT / "class67-formal-closure.json"))
        self.assertEqual(checkpoint["original_closure_manifest"]["sha256"], sha256(CHECKPOINT / "class67-original-closure.json"))
        self.assertEqual(checkpoint["recovery_replay"]["summary_sha256"], sha256(CHECKPOINT / "recovery-replay.summary.json"))
        self.assertEqual(replay["fresh_closure_sha256"], checkpoint["closure_manifest"]["sha256"])
        self.assertTrue(replay["equivalent_logical_coverage"])
        self.assertEqual(replay["fresh_root_verification"]["count"], 42)
        self.assertEqual(replay["fresh_profile_verification"]["count"], 1100)
        self.assertEqual(sum(x["count"] for x in replay["fresh_profile_verification"]["sources"]), 1100)
        self.assertEqual(len(replay["original_verification_manifest_paths_missing_from_archive"]), 4)
        self.assertEqual(closure["verifier"]["required_flag"], "--requireUnsat")

    def test_checkpoint_hashes(self):
        entries = (CHECKPOINT / "SHA256SUMS").read_text().splitlines()
        expected = sorted(p.name for p in CHECKPOINT.iterdir() if p.name != "SHA256SUMS")
        actual = []
        for line in entries:
            digest, name = line.split("  ", 1)
            self.assertEqual(sha256(CHECKPOINT / name), digest)
            actual.append(name)
        self.assertEqual(sorted(actual), expected)


if __name__ == "__main__":
    unittest.main()
