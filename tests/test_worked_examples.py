"""Run the worked examples as part of the ordinary repository checks."""

import doctest
import unittest
from pathlib import Path


EXAMPLES = Path(__file__).resolve().parents[1] / "examples"


def load_tests(loader, tests, pattern):
    for name in ("model-check.md", "manuscript-edit.md"):
        tests.addTests(doctest.DocFileSuite(str(EXAMPLES / name), module_relative=False))
    return tests


if __name__ == "__main__":
    unittest.main()
