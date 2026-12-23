from io import StringIO
import unittest
from csv_profile import profile


class ProfileTests(unittest.TestCase):
    def test_counts_and_ranges(self):
        data = profile(StringIO("x,y\n1,\n-3,  \n7,abc\n"))
        self.assertEqual(data["rows"], 3)
        self.assertEqual(data["columns"]["x"], {"present": 3, "blank": 0, "numeric": 3, "min": -3, "max": 7})
        self.assertEqual(data["columns"]["y"]["blank"], 2)

    def test_nonfinite(self):
        data = profile(StringIO("x\nNaN\ninf\n2\n"))["columns"]["x"]
        self.assertEqual(data["numeric"], 1)
        self.assertEqual(data["min"], 2)

    def test_header_only(self):
        self.assertEqual(profile(StringIO("x,y\n"))["rows"], 0)

    def test_bad_headers(self):
        for text in ("", "x,x\n", "x, \n"):
            with self.subTest(text=text), self.assertRaises(ValueError):
                profile(StringIO(text))

    def test_ragged(self):
        with self.assertRaisesRegex(ValueError, "row 2"):
            profile(StringIO("x,y\n1\n"))


if __name__ == "__main__":
    unittest.main()
