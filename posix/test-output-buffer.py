#!/usr/bin/env python3
"""Regression test for maximum token expansion."""

import pathlib
import subprocess
import tempfile
import unittest


BASTOTXT = pathlib.Path(__file__).with_name("bastotxt")


class OutputBufferTests(unittest.TestCase):
    def test_maximum_length_line_can_expand_safely(self):
        # The stored line is 255 bytes, but its tokens expand to over 2 KiB.
        program = (
            bytes.fromhex("0d 00 0a ff")
            + bytes([0xC4]) * 251
            + bytes.fromhex("0d ff")
        )
        with tempfile.TemporaryDirectory() as directory:
            source = pathlib.Path(directory, "input,ffb")
            source.write_bytes(program)
            output = subprocess.run(
                (BASTOTXT, "-i", source),
                check=True,
                stdout=subprocess.PIPE,
            ).stdout

        self.assertEqual(output, b"10" + b"STRING$(" * 251 + b"\n")


if __name__ == "__main__":
    unittest.main()
