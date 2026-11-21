import unittest
from htmlnode import *


class TestHTMLNode(unittest.TestCase):
    def test_multiple(self):
        node = HTMLNode(None, None, None, {"href": "https://www.google.com", "target": "_blank"})
        self.assertEqual(node.props_to_html(),' href="https://www.google.com" target="_blank"')

    def test_props(self):
        node = HTMLNode('a', 'text', None, {'href': 'https://www.google.com'})
        self.assertEqual(node.props_to_html(), ' href="https://www.google.com"')

    def test_noprops(self):
        node = HTMLNode()
        self.assertIsNone(node.props)

    def test_empty_props(self):
        node = HTMLNode(None, None, None, {})
        self.assertEqual('', node.props_to_html())


if __name__ == "__main__":
    unittest.main()
