import os
import unittest

from a3py.simplified import env


class T(unittest.TestCase):
    test_key = "test_key"

    def tearDown(self) -> None:
        super().tearDown()
        os.environ.pop(self.test_key, None)

    def test__get_str(self):
        self.assertEqual(env.get_str(self.test_key), None)
        os.environ[self.test_key] = "None"
        self.assertEqual(env.get_str(self.test_key), None)
        self.assertEqual(env.get_str(self.test_key, default="fallback"), "fallback")

        v = "abc"
        self.assertEqual(env.get_str(self.test_key, default=v), v)

        os.environ[self.test_key] = v
        self.assertEqual(env.get_str(self.test_key), v)

    def test__get_int(self):
        self.assertEqual(env.get_int(self.test_key), None)

        v = 123
        self.assertEqual(env.get_int(self.test_key, default=v), v)

        os.environ[self.test_key] = str(v)
        self.assertEqual(env.get_int(self.test_key), v)

        sv = "abc"
        os.environ[self.test_key] = str(sv)
        self.assertEqual(env.get_int(self.test_key), None)
        self.assertEqual(env.get_int(self.test_key, default=v), v)

        os.environ[self.test_key] = ""
        self.assertEqual(env.get_int(self.test_key, default=v), v)

    def test__get_bool(self):
        self.assertEqual(env.get_bool(self.test_key), None)

        v = True
        self.assertEqual(env.get_bool(self.test_key, default=v), v)

        os.environ[self.test_key] = str(v)
        self.assertEqual(env.get_bool(self.test_key), v)

        os.environ[self.test_key] = "123"
        self.assertEqual(env.get_bool(self.test_key), False)

    def test__get_bool__true_values(self):
        for raw in ("True", "true", "TRUE", "t", "T", "1", "yes", "YES", "on", "  true  "):
            with self.subTest(raw=raw):
                os.environ[self.test_key] = raw
                self.assertTrue(env.get_bool(self.test_key))

    def test__get_bool__false_values(self):
        for raw in ("False", "false", "FALSE", "f", "0", "no", "off", "123"):
            with self.subTest(raw=raw):
                os.environ[self.test_key] = raw
                self.assertFalse(env.get_bool(self.test_key, default=True))

    def test__get_bool__empty_uses_default(self):
        os.environ[self.test_key] = ""
        self.assertIsNone(env.get_bool(self.test_key))
        self.assertTrue(env.get_bool(self.test_key, default=True))
        self.assertFalse(env.get_bool(self.test_key, default=False))
