import unittest
import app


class Tests(unittest.TestCase):
    def test_mask(self):
        value = app.mask("ticket=42 for demo@example.org")
        self.assertEqual(value, "ticket=[ID] for [EMAIL]")
        self.assertEqual(app.mask(value), value)
        self.assertEqual(app.mask("demo at example dot org"), "demo at example dot org")
        with self.assertRaises(TypeError):
            app.mask(None)
