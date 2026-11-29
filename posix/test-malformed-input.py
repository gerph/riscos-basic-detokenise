#!/usr/bin/env python3
"""Regression tests for truncated tokenised BASIC input."""

import pathlib
import subprocess
import tempfile
import unittest


BASTOTXT = pathlib.Path(__file__).with_name("bastotxt")


class MalformedInputTests(unittest.TestCase):
    def run_input(self, program):
        with tempfile.TemporaryDirectory() as directory:
            source = pathlib.Path(directory, "input,ffb")
            source.write_bytes(program)
            return subprocess.run(
                (BASTOTXT, "-i", source),
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
            )

    def test_empty_file_is_not_an_end_marker(self):
        result = self.run_input(b"")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn(b"truncated", result.stderr)

    def test_truncated_line_body_is_rejected(self):
        result = self.run_input(bytes.fromhex("0d 00 0a 06 f1"))
        self.assertNotEqual(result.returncode, 0)
        self.assertIn(b"truncated", result.stderr)

    def test_invalid_line_marker_is_rejected(self):
        result = self.run_input(bytes.fromhex("00 ff"))
        self.assertNotEqual(result.returncode, 0)
        self.assertIn(b"invalid line marker", result.stderr)


if __name__ == "__main__":
    unittest.main()
