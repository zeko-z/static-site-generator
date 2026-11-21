import unittest
from htmlnode import *
from textnode import *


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
    
    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_props(self):
        node = LeafNode("a", "Clickit", {"href": "https://www.google.com"})
        self.assertEqual(node.to_html(), '<a href="https://www.google.com">Clickit</a>')

    def test_leaf_h(self):
        node = LeafNode("h", "Header baby")
        self.assertEqual(node.to_html(), "<h>Header baby</h>")

    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")


    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )

    def test_parent_nochildren(self):
        parent_node = ParentNode("a", None)
        with self.assertRaises(ValueError):
            parent_node.to_html()

    def test_parent_manychildren(self):
        child_node1 = LeafNode("p", "first child")
        child_node2 = LeafNode(None, "second child")
        parent_node = ParentNode("div", [child_node1, child_node2])
        self.assertEqual(parent_node.to_html(), "<div><p>first child</p>second child</div>")

    def test_parent_nested(self):
        child_node = LeafNode(None, "whatever")
        parent1 = ParentNode("p", [child_node])
        parent2 = ParentNode("span", [parent1])
        parent_final = ParentNode("div", [parent2])
        self.assertEqual(parent_final.to_html(), "<div><span><p>whatever</p></span></div>")

    def test_text(self):
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")

    def test_image(self):
        node = TextNode("alt text", TextType.IMAGE, "https://www.google.com")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "img")
        self.assertEqual(html_node.props, {"src": "https://www.google.com", "alt": "alt text"})

    def test_link(self):
        node = TextNode("a link", TextType.LINK, "https://www.google.com")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "a")
        self.assertEqual(html_node.props, {"href": "https://www.google.com"})

if __name__ == "__main__":
    unittest.main()
