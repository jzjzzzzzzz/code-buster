import argparse
import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path

from main import _read_input, build_parser, main, run_codec


class CommandLineTests(unittest.TestCase):
    def parse(self, arguments: list[str]) -> argparse.Namespace:
        return build_parser().parse_args(arguments)

    def test_explicit_caesar_encoding(self):
        args = self.parse(["--cipher", "caesar", "--encode", "--shift", "3", "Hello!"])
        self.assertEqual(run_codec(args, "Hello!"), "Khoor!")

    def test_explicit_vigenere_decoding(self):
        args = self.parse(["--cipher", "vigenere", "--key", "LEMON", "Lxfopv"])
        self.assertEqual(run_codec(args, "Lxfopv"), "Attack")

    def test_input_file_is_read_as_utf8(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory, "cipher.txt")
            path.write_text("KHOOR ZRUOG\n", encoding="utf-8")
            args = self.parse(["--input-file", str(path)])
            self.assertEqual(_read_input(args), "KHOOR ZRUOG")

    def test_json_output_contains_ranked_result(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            status = main(["--json", "KHOOR", "ZRUOG"])
        payload = json.loads(output.getvalue())
        self.assertEqual(status, 0)
        self.assertEqual(payload["best"]["text"], "HELLO WORLD")


if __name__ == "__main__":
    unittest.main()
