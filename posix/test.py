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
    def test_encoded_line_reference(self):
        # 10 GOTO 100; 100 PRINT "OK"
        program = bytes.fromhex(
            "0d 00 0a 09 e5 8d 44 64 40 "
            "0d 00 64 09 f1 22 4f 4b 22 "
            "0d ff"
        )
        self.assertEqual(detokenise(program), b'10GOTO100\n100PRINT"OK"\n')


if __name__ == "__main__":
    unittest.main()
