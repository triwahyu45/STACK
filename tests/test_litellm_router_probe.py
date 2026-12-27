"""Unit tests for templates/litellm_router_probe.py."""

import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "templates"))
import litellm_router_probe as lr  # noqa: E402


class TestLiteLLMRouterProbe(unittest.TestCase):
    def test_percentile_math(self):
        self.assertEqual(lr.percentile([42.0], 95.0), 42.0)
        self.assertAlmostEqual(lr.percentile([10.0, 20.0, 30.0, 40.0], 50.0), 25.0)
        self.assertAlmostEqual(lr.percentile([10.0, 20.0, 30.0, 40.0], 95.0), 38.5)
        with self.assertRaises(ValueError):
            lr.percentile([], 50.0)

    def test_mock_router_probe_and_key_redaction(self):
        lr._self_test()


if __name__ == "__main__":
    unittest.main()
