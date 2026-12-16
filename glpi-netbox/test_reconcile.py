import unittest
from reconcile import compare


class TestComparison(unittest.TestCase):
    def test_match(self):
        self.assertEqual(list(compare({"A": "192.0.2.1"}, {"A": "192.0.2.1"})), [])

    def test_changed(self):
        result = list(compare({"A": "192.0.2.1"}, {"A": "192.0.2.2"}))
        self.assertEqual(result, ["A | ожидался 192.0.2.1, обнаружен 192.0.2.2"])

    def test_missing_and_new(self):
        result = list(compare({"B": "192.0.2.1"}, {"A": "192.0.2.1"}))
        self.assertEqual(result, ["A | отсутствует в эталоне",
                                  "B | отсутствует в инвентаризации"])
