#!/usr/bin/env python3
"""Regression tests for bounded LIBRARY statement parsing."""

import pathlib
import subprocess
import tempfile
import unittest


BASTOTXT = pathlib.Path(__file__).with_name("bastotxt")


class LibraryJoinTests(unittest.TestCase):
    def test_long_library_name_is_joined(self):
        name = "a" * 120
        statement = bytes.fromhex("c8 9b 20 22") + name.encode() + b'"'
        line = bytes((0x0D, 0, 10, len(statement) + 4)) + statement
        program = line + bytes.fromhex("0d ff")

        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            (root / "input,ffb").write_bytes(program)
            (root / name).write_bytes(bytes.fromhex("0d ff"))
            result = subprocess.run(
                (BASTOTXT, "-j", "-i", "input,ffb"),
                cwd=root,
                check=True,
                stdout=subprocess.PIPE,
            ).stdout

        self.assertIn(b'10LIBRARY "' + name.encode() + b'"\n', result)


if __name__ == "__main__":
    unittest.main()
