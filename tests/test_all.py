import unittest

from tests.test_database import test_database
from tests.test_context_engine import test_context_reconstruction
from tests.test_failure_memory import test_failure_memory
from tests.test_decision_lifeline import test_decision_lifeline


class ContinuityTests(unittest.TestCase):

    def test_database(self):
        test_database()

    def test_context(self):
        test_context_reconstruction()

    def test_failure_memory(self):
        test_failure_memory()

    def test_decision_lifeline(self):
        test_decision_lifeline()


if __name__ == "__main__":
    unittest.main()