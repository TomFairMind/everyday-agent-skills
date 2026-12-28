import csv
import io
import sys
import unittest
from pathlib import Path

skill = Path(__file__).resolve().parents[1] / "skills" / "document-number-check"
sys.path.insert(0, str(skill / "scripts"))
from check import check, demo


def table(*rows):
    return io.StringIO("line_id,revision,amount_cents\n" + "\n".join(rows))


class Reconcile(unittest.TestCase):
    def test_original_fixture(self):
        with (skill / "examples" / "revisions.csv").open(newline="") as f:
            result = check(f)
        self.assertEqual(result["confirmed"], ["A", "C", "D", "F"])
        data = result["source"]
        self.assertEqual(data["subtotal_cents"], 25550)
        self.assertIsNone(data["total_cents"])
        self.assertEqual(data["review"]["B"]["readings"], {"500": [4], "550": [5]})
        self.assertEqual(data["review"]["E"]["reason"], "blank")

    def test_leading_zeros(self):
        r = check(demo("007"), demo("7"))
        self.assertEqual(r["source"], r["export"])
        self.assertEqual((r["source"]["records"], r["source"]["total_cents"]), (501, 503500))
        self.assertEqual((r["source_only"], r["export_only"]), (["007"], ["7"]))
        self.assertEqual(r["status"], "review")

    def test_both_codes_can_exist(self):
        r = check(table("007,1,3500", "7,1,3500"), table("7,1,3500", "007,1,3500"))
        self.assertEqual(r["status"], "match")
        self.assertEqual(r["source"]["total_cents"], 7000)

    def test_numeric_revision_and_repeats(self):
        r = check(table("A,10,8", "A,9,9", "A,10,8"), table("A,10,8"))
        self.assertEqual(r["status"], "match")
        self.assertEqual(r["source"]["total_cents"], 8)

    def test_same_total_swapped_amounts(self):
        r = check(table("A,1,5", "B,1,6"), table("B,1,5", "A,1,6"))
        self.assertEqual(sorted(r["revision_or_amount_changed"]), ["A", "B"])
        self.assertEqual(r["status"], "review")

    def test_latest_blank_does_not_restore_old_amount(self):
        r = check(table("A,1,9", "A,2,"), table("A,2,0"))
        self.assertEqual(r["status"], "review")
        self.assertEqual(r["export_only"], [])
        self.assertIsNone(r["source"]["total_cents"])

    def test_missing_totals_cannot_match(self):
        for bad in ("", "N/A", "3.5", "1_000"):
            row = "A,2," + bad
            self.assertEqual(check(table(row), table(row))["status"], "review")

    def test_ambiguous_record_rejected(self):
        for row in ("", ",1,5", "A,1,3,2", " A,1,2", "A,x,9", '"A,1,5'):
            with self.assertRaises((ValueError, csv.Error)):
                check(table(row))

    def test_same_revision_conflict_in_both_orders(self):
        for x, y in (("0", ""), ("9", "5"), ("05", "5")):
            for a, b in ((x, y), (y, x)):
                r = check(table(f"A,1,{a}", f"A,1,{b}"))
                self.assertEqual(r["source"]["review"]["A"]["reason"], "conflict")

    def test_revision_alone_matters(self):
        self.assertEqual(check(table("x,1,2"), table("x,2,2"))["status"], "review")

    def test_equivalent_revision_spelling(self):
        r = check(table("007,10,3500", "007,2,1000", "007,010,4000"))
        self.assertEqual(r["source"]["review"]["007"]["reason"], "conflict")
        self.assertIsNone(r["source"]["total_cents"])

    def test_equal_revisions_text_ids(self):
        r = check(table("NA,1,0", "na,1,0"), table("na,1,0", "NA,01,0"))
        self.assertEqual((r["status"], r["source"]["confirmed_ids"]), ("match", 2))

    def test_newer_blank_in_both_files(self):
        rows = ["T1,9,1000", "T1,10,"]
        r = check(table(*rows), table(*reversed(rows)))
        self.assertEqual(r["status"], "review")
        self.assertIsNone(r["source"]["total_cents"])
        self.assertEqual(r["source"]["subtotal_cents"], 0)

    def test_locate_each_break_in_latest_records_only(self):
        left = table("A,2,50", "B,1,15", "A,1,1", "007,1,99", "A,2,50")
        right = table("A,2,51", "7,1,99", "B,1,15")
        out = check(left, right)
        self.assertEqual(out["break_records"], {
            "007": {"source": [4], "export": []},
            "7": {"source": [], "export": [2]},
            "A": {"source": [1, 5], "export": [1]}})
        self.assertEqual(out["revision_or_amount_changed"]["A"]["source"], (2, 50))

    def test_conflicting_and_blank_locations_on_both_sides(self):
        left = table("C,2,50", "C,2,55", "D,2,", "C,1,90")
        right = table("D,2,0", "C,2,50")
        out = check(left, right)
        self.assertEqual(out["break_records"]["C"], {"source": [1, 2], "export": [2]})
        self.assertEqual(out["break_records"]["D"], {"source": [3], "export": [1]})
        self.assertIsNone(out["source"]["total_cents"])

    def test_unchanged_rows_stay_out_of_locations(self):
        out = check(table("A,1,5", "A,2,6"), table("A,2,6", "A,2,6"))
        self.assertEqual(out["break_records"], {})
        self.assertEqual(out["status"], "match")
