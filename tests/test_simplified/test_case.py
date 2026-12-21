import unittest

from a3py.simplified import case


class T(unittest.TestCase):
    def test__snake2camel__success(self):
        self.assertEqual(case.snake2camel("phone"), "Phone")
        self.assertEqual(case.snake2camel("phone_number"), "PhoneNumber")
        self.assertEqual(case.snake2camel("p_n"), "PN")

    def test__snake2camel__edge_cases(self):
        self.assertEqual(case.snake2camel(""), "")
        self.assertEqual(case.snake2camel("user_ID"), "UserID")
        self.assertEqual(case.snake2camel("hello__world"), "HelloWorld")
        self.assertEqual(case.snake2camel("_private_name"), "PrivateName")
        self.assertEqual(case.snake2camel("version_2_update"), "Version2Update")

    def test__camel2snake__success(self):
        self.assertEqual(case.camel2snake("Phone"), "phone")
        self.assertEqual(case.camel2snake("PhoneNumber"), "phone_number")
        self.assertEqual(case.camel2snake("PN"), "pn")

    def test__camel2snake__acronyms(self):
        self.assertEqual(case.camel2snake("HTTPRequest"), "http_request")
        self.assertEqual(case.camel2snake("parseJSON"), "parse_json")
        self.assertEqual(case.camel2snake("getHTTPResponseCode"), "get_http_response_code")
        self.assertEqual(case.camel2snake("parseJSON2XML"), "parse_json2_xml")
        self.assertEqual(case.camel2snake("hashSHA256"), "hash_sha256")
        self.assertEqual(case.camel2snake("already_snake"), "already_snake")
