import unittest

from tally import count, report


class TallyTest(unittest.TestCase):
    def test_counts_each_word(self):
        self.assertEqual(count("a rose is a rose"), {"a": 2, "rose": 2, "is": 1})

    def test_reports_most_common_first(self):
        self.assertEqual(report(count("Oslo is cold and Oslo is far"), 2), "Oslo 2\nis 2")

    def test_ignores_case(self):
        self.assertEqual(report(count("the cat and The dog"), 1), "the 2")
