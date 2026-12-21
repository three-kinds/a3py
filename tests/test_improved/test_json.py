import unittest

from a3py.improved import json


class T(unittest.TestCase):
    def test__fast_json_dumps__success(self):
        self.assertEqual(json.fast_dumps({"a": "b"}), '{"a":"b"}')

    def test__fast_json_dumps__options(self):
        self.assertEqual(json.fast_dumps({"b": 1, "a": "中文"}, sort_keys=True), '{"a":"中文","b":1}')
        self.assertEqual(json.fast_dumps({"a": "中文"}, ensure_ascii=True), '{"a":"\\u4e2d\\u6587"}')
        self.assertEqual(json.fast_dumps({"a": [1, 2]}, indent=2), '{\n  "a": [\n    1,\n    2\n  ]\n}')

    def test__fast_json_loads__success(self):
        self.assertEqual(json.fast_loads("[1, 2, 3]"), [1, 2, 3])

    def test__fast_json_loads__bytes(self):
        self.assertEqual(json.fast_loads(b'{"a": 1}'), {"a": 1})
        self.assertEqual(json.fast_loads(bytearray(b"[true, null]")), [True, None])
