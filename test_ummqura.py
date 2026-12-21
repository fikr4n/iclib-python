import unittest
from iclib.hijri import ummqura


class TestUmmQuraBounds(unittest.TestCase):
    def test_valid_boundary_dates(self):
        self.assertEqual(ummqura.to_gregorian(1420, 1, 1), (1999, 4, 17))
        y, m, d, _ = ummqura.from_gregorian(2029, 5, 14)
        self.assertEqual((y, m, d), (1450, 12, 30))
        self.assertEqual(ummqura.to_gregorian(1450, 12, 30), (2029, 5, 14))

    def test_out_of_range_year_raises_index_error(self):
        # 1451-01-01 maps to index == len(_month_len), which previously bypassed `index > len(_month_len)`.
        with self.assertRaises(IndexError):
            ummqura.to_gregorian(1451, 1, 1)

    def test_invalid_month_raises_value_error(self):
        with self.assertRaises(ValueError):
            ummqura.to_gregorian(1445, 0, 1)
        with self.assertRaises(ValueError):
            ummqura.to_gregorian(1445, 13, 1)


if __name__ == "__main__":
    unittest.main()
