import os
from unittest import TestCase
from unittest.mock import patch

from confite import Confite


class TestAdd(TestCase):
    @patch.dict(os.environ, {}, clear=True)
    def test_add_is_local_to_one_instance(self):
        config = Confite([])
        other = Confite([])
        config.add("KEY_NAME", "some value")

        self.assertTrue(config.has_value("KEY_NAME"))
        self.assertEqual(config.as_str("KEY_NAME"), "some value")
        self.assertFalse(other.has_value("KEY_NAME"))
        self.assertNotIn("KEY_NAME", os.environ)

    @patch.dict(os.environ, {"PORT": "8080"})
    def test_override_does_not_change_environment(self):
        config = Confite(["PORT"])
        config.add("PORT", "9000")

        self.assertEqual(config.as_int("PORT"), 9000)
        self.assertEqual(Confite(["PORT"]).as_int("PORT"), 8080)

    def test_add_supports_existing_list_conversions(self):
        config = Confite([])
        config.add("IDS", '[1, "2"]')

        self.assertEqual(config.as_list_of_int("IDS"), [1, 2])
        self.assertEqual(config.as_list_of_str("IDS"), ["1", "2"])
