import re
import unittest
from pathlib import Path


class TestNightlyBenchmarkConfig(unittest.TestCase):
    """Regression tests for benchmarking/nightly-benchmark.yaml."""

    def test_dataset_references_are_defined(self):
        """Every {dataset:NAME,TYPE} placeholder must match a defined dataset."""
        repo_root = Path(__file__).parents[1]
        yaml_path = repo_root / "benchmarking" / "nightly-benchmark.yaml"
        self.assertTrue(
            yaml_path.exists(),
            f"Benchmark config not found at {yaml_path}",
        )
        content = yaml_path.read_text()

        defined_datasets = set()
        in_datasets_section = False
        in_entries_section = False

        for raw_line in content.splitlines():
            line = raw_line.strip()
            if line == "datasets:":
                in_datasets_section = True
                in_entries_section = False
                continue
            if line == "entries:":
                in_datasets_section = False
                in_entries_section = True
                continue

            if in_datasets_section:
                match = re.match(r'- name:\s*"([^"]+)"', line)
                if match:
                    defined_datasets.add(match.group(1))

            if in_entries_section:
                for name, _dtype in re.findall(r"\{dataset:([^,}]+),([^}]+)\}", line):
                    self.assertIn(
                        name,
