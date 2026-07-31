import unittest
from pathlib import Path


README = Path(__file__).parent.parent / "benchmarking" / "README.md"


class TestReadmeConsistency(unittest.TestCase):
    def test_viewer_path_placeholders_use_host_visible_path(self):
        text = README.read_text()
        for placeholder in ("{results_path}", "{session_path}"):
            marker = f"| `{placeholder}` |"
            idx = text.find(marker)
            self.assertGreater(idx, -1, f"Missing placeholder row for {placeholder}")
            end = text.find("\n", idx)
            row = text[idx:end]
            self.assertNotIn(
                "unmapped to the host-visible path",
                row,
                f"{placeholder} row incorrectly says 'unmapped'",
            )
            self.assertIn(
                "mapped to the host-visible path",
