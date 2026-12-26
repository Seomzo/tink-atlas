import unittest

from demo import Lease, recall


class LeaseTest(unittest.TestCase):
    def setUp(self):
        self.lease = Lease("Studio", "proof", 12)
        self.notes = {("Studio", "proof"): "blue", ("Gallery", "proof"): "red"}

    def test_in_scope(self):
        self.assertEqual(recall(self.lease, "Studio", "proof", 9, self.notes), "blue")

    def test_other_workspace_or_task(self):
        for space, task in [("Gallery", "proof"), ("Studio", "draft")]:
            self.assertIn("Outside", recall(self.lease, space, task, 9, self.notes))

    def test_expiry_is_exclusive(self):
        self.assertIn("Expired", recall(self.lease, "Studio", "proof", 12, self.notes))
