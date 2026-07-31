import re
import unittest
from pathlib import Path


class TestNightlyBenchmarkConfig(unittest.TestCase):
    def test_dataset_placeholders_resolve_to_defined_datasets(self):
        """Every {dataset:<name>,<format>} placeholder must name a defined dataset."""
        config_path = (
            Path(__file__).parent.parent / "benchmarking" / "nightly-benchmark.yaml"
        )
        self.assertTrue(config_path.exists(), f"Config not found: {config_path}")
        content = config_path.read_text()

        # Collect dataset names from the 'datasets:' section
        dataset_names = set()
        in_datasets = False
        for line in content.splitlines():
            stripped = line.lstrip()
            if stripped.startswith("datasets:"):
                in_datasets = True
                continue
            if in_datasets:
                # Stop when we leave the datasets section (next top-level key)
                if not line.startswith(" ") and stripped and not stripped.startswith("#"):
                    break
                match = re.match(r'\s*-\s*name:\s*"([^"]+)"', line)
                if match:
                    dataset_names.add(match.group(1))

        self.assertTrue(dataset_names, "No datasets defined in config")

        # Collect all {dataset:name,format} placeholders
        placeholders = re.findall(r"\{dataset:([^,}]+),([^}]+)\}", content)
        self.assertTrue(placeholders, "No dataset placeholders found")

        for name, fmt in placeholders:
            self.assertIn(
