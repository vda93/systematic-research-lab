"""Reproducibility checks for the separate US500 timing extension."""

from copy import deepcopy
import hashlib
import json
from pathlib import Path
import unittest
from xml.etree import ElementTree

from scripts.render_us500_timing import build, validate

ROOT = Path(__file__).resolve().parents[1]


class US500TimingTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ROOT / "data/us500-timing-public.json").read_text(encoding="utf-8"))

    def test_source_extract_and_frozen_join(self):
        d = self.data
        validate(d)
        rows = [
            ",".join("x" if v is None else "n" if isinstance(v, str) else str(v)
                     for v in row["mean_milli_R"])
            for row in d["grid"]
        ]
        self.assertEqual(hashlib.sha256("\n".join(rows).encode()).hexdigest(),
                         d["extraction_pins"]["rounded_grid_sha256"])
        pairs = sorted(d["oos"]["pairs"],
                       key=lambda r: f'{r["anchor"]}:{r["or_minutes"]}:{r["direction"][0]}')
        lines = [
            ",".join(map(str, [r["anchor"], r["or_minutes"], r["direction"][0],
                              r["discovery_trades"], r["discovery_total_micro_R"],
                              r["oos_trades"], r["oos_total_micro_R"],
                              int(r["inference_eligible"])]))
            for r in pairs
        ]
        self.assertEqual(hashlib.sha256("\n".join(lines).encode()).hexdigest(),
                         d["extraction_pins"]["rounded_join_sha256"])
        self.assertEqual(sum(r["oos_total_micro_R"] * r["discovery_trades"]
                             < r["discovery_total_micro_R"] * r["oos_trades"]
                             for r in pairs), 86)
        self.assertEqual(sum(r["discovery_total_micro_R"] > 50000 * r["discovery_trades"]
                             for r in pairs), 45)

    def test_primary_and_conditional_counts(self):
        d = self.data
        primary = next(r for r in d["oos"]["pairs"] if r["role"] == "PRIMARY")
        annual = d["primary_annual"]
        for rows, n, wins, total in [
            (annual[:4], 418, 189, primary["discovery_total_micro_R"]),
            (annual[4:], 320, 128, primary["oos_total_micro_R"]),
        ]:
            self.assertEqual(sum(r[1] for r in rows), n)
            self.assertEqual(sum(r[2] for r in rows), wins)
            self.assertLessEqual(abs(sum(r[3] for r in rows) - total), 2)
            self.assertTrue(all(r[4] == r[3] - r[1] * 50000 for r in rows))
        paths = d["first_passage"]
        self.assertEqual(sum(r["discovery_count"] for r in paths), 418)
        self.assertEqual(sum(r["oos_count"] for r in paths), 320)
        self.assertEqual(sum(r["discovery_targets"] for r in paths), 189)
        self.assertEqual(sum(r["oos_targets"] for r in paths), 128)
        p = d["primary_payoff"]
        expected = (primary["oos_total_micro_R"] / 320 -
                    primary["discovery_total_micro_R"] / 418)
        self.assertAlmostEqual(expected / 1e6,
            sum(p[k] for k in ("frequency_component_micro_R",
                               "winner_size_component_micro_R",
                               "loser_size_component_micro_R")) / 1e6, places=5)
        self.assertEqual(d["calibration"][-1][1:], [6593, 18641, 50000])
        self.assertEqual(d["decision"]["prospective_trial"], "WITHDRAWN_BEFORE_RELEASE")

    def test_reproduction_and_offline_copies(self):
        for name, svg in build(self.data).items():
            with self.subTest(figure=name):
                self.assertEqual(ElementTree.fromstring(svg).tag, "{http://www.w3.org/2000/svg}svg")
                for folder in ("figures", "docs/plots"):
                    self.assertEqual((ROOT / folder / name).read_bytes(), svg.encode("utf-8"))

    def test_incomplete_inputs_fail_closed(self):
        d = deepcopy(self.data)
        d["oos"]["pairs"].pop()
        with self.assertRaises(ValueError):
            validate(d)
        d = deepcopy(self.data)
        d["grid"][0]["mean_milli_R"].pop()
        with self.assertRaises(ValueError):
            validate(d)

    def test_clock_and_anchor_identity_fail_closed(self):
        for field, value in (
            ("clock", "UTC"),
            ("grid_anchor_minutes", [minute + 15 for minute in range(0, 1440, 15)]),
        ):
            with self.subTest(field=field):
                d = deepcopy(self.data)
                d[field] = value
                with self.assertRaisesRegex(ValueError, "clock or anchor identity"):
                    build(d)


if __name__ == "__main__":
    unittest.main()
