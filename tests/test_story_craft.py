import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills" / "story-craft" / "scripts"))
from route_check import check_routes, unique_states


class StoryRoutes(unittest.TestCase):
    def test_duplicate_state_cannot_hide_an_unwinnable_loop(self):
        raw = '{"gate":["hall"],"hall":["gate"],"hall":["board"],"board":[]}'
        with self.assertRaisesRegex(ValueError, "Duplicate state"):
            json.loads(raw, object_pairs_hook=unique_states)

    def test_loop_with_and_without_an_exit(self):
        links = {"gate": ["board", "wait"], "wait": ["hall"], "hall": ["wait"], "board": []}
        self.assertTrue(all(choices for state, choices in links.items() if state != "board"))
        self.assertEqual(check_routes(links, "gate", ["board"])["no_exit"], ["hall", "wait"])
        links["hall"].append("board")
        self.assertEqual(check_routes(links, "gate", ["board"])["no_exit"], [])

    def test_separate_states_at_one_location(self):
        links = {"gate": ["paid", "unpaid"], "paid": ["board"], "unpaid": ["unpaid"],
                 "board": [], "home": [], "unused": ["unused"]}
        self.assertEqual(check_routes(links, "gate", ["board", "home"]),
                         {"no_exit": ["unpaid"], "unreachable_endings": ["home"]})

    def test_open_ending_must_be_declared(self):
        links = {"start": ["stay", "leave"], "stay": [], "leave": []}
        self.assertEqual(check_routes(links, "start", ["leave"])["no_exit"], ["stay"])
        self.assertEqual(check_routes(links, "start", ["leave", "stay"])["no_exit"], [])

    def test_invalid_maps(self):
        for links in ({"a": ["missing"], "b": []}, {"a": [], "b": ["a"]}):
            with self.assertRaises(ValueError):
                check_routes(links, "a", ["b"])
