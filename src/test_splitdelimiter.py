import re
import unittest
from textnode import *
from htmlnode import *
from splitdelimiter import *

class TestSplitter(unittest.TestCase):
    def test_node(self):
        node = TextNode("This is text with a `code block` word", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        self.assertEqual(new_nodes, [TextNode("This is text with a ", TextType.TEXT), TextNode("code block", TextType.CODE), TextNode(" word", TextType.TEXT)])

    def test_nodes(self):
        node1 = TextNode("This is text with a `code block` word", TextType.TEXT)
        node2 = TextNode("code block", TextType.CODE)
        newnodes = split_nodes_delimiter([node1, node2], "`", TextType.CODE)
        self.assertEqual(newnodes, [
            TextNode("This is text with a ", TextType.TEXT),
            TextNode("code block", TextType.CODE),
            TextNode(" word", TextType.TEXT),
            TextNode("code block", TextType.CODE)
        ])


if __name__ == "__main__":
    unittest.main()

