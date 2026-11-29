#!/usr/bin/env python3
"""Regression tests for the POSIX Basic detokeniser."""

import pathlib
import subprocess
import tempfile
import unittest


BASTOTXT = pathlib.Path(__file__).with_name("bastotxt")


def detokenise(program):
    with tempfile.TemporaryDirectory() as directory:
        source = pathlib.Path(directory, "input,ffb")
        source.write_bytes(program)
        return subprocess.run(
            (BASTOTXT, "-i", source),
            check=True,
            stdout=subprocess.PIPE,
        ).stdout


class DetokeniseTests(unittest.TestCase):
    def test_token_byte_after_rem_is_literal(self):
        # The &80 after REM is data, not the AND token.
        program = bytes.fromhex("0d 00 0a 07 f4 20 80 0d ff")
        self.assertEqual(detokenise(program), b"10REM \x80\n")


if __name__ == "__main__":
    unittest.main()
