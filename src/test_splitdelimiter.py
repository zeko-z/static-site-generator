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

class TestImageSplitter(unittest.TestCase):
    def test_node_multiple_images(self):
        node = TextNode("This is some text with one image ![A bear in a lake](https://tinyurl.com/5ajzmkmd), a second image ![A pink car](https://tinyurl.com/yd4tm4n3), and one image at the end. ![A beautiful seal](https://tinyurl.com/2puet3kk)", TextType.TEXT)
        newnodes = split_nodes_image([node])
        self.assertEqual(newnodes, [
            TextNode("This is some text with one image ", TextType.TEXT),
            TextNode("A bear in a lake", TextType.IMAGE, "https://tinyurl.com/5ajzmkmd"),
            TextNode(", a second image ", TextType.TEXT),
            TextNode("A pink car", TextType.IMAGE, "https://tinyurl.com/yd4tm4n3"),
            TextNode(", and one image at the end. ", TextType.TEXT),
            TextNode("A beautiful seal", TextType.IMAGE, "https://tinyurl.com/2puet3kk"),
            ]
        )

    def test_initial_image(self):
        node = TextNode("![A bear in a lake](https://tinyurl.com/5ajzmkmd) This is some text that begins with an image.", TextType.TEXT)
        newnodes = split_nodes_image([node])
        self.assertEqual(newnodes, [
            TextNode("A bear in a lake", TextType.IMAGE, "https://tinyurl.com/5ajzmkmd"),
            TextNode(" This is some text that begins with an image.", TextType.TEXT),
            ]
        )

class TestLinkSplitter(unittest.TestCase):
    def test_multiple_links(self):
        node = TextNode("This is some text with [one link](https://www.google.com), [another link](https://www.wikipedia.org), and a [link at the end.](https://www.youtube.com)", TextType.TEXT)
        newnodes = split_nodes_link([node])
        self.assertEqual(newnodes, [
            TextNode("This is some text with ", TextType.TEXT),
            TextNode("one link", TextType.LINK, "https://www.google.com"),
            TextNode(", ", TextType.TEXT),
            TextNode("another link", TextType.LINK, "https://www.wikipedia.org"),
            TextNode(", and a ", TextType.TEXT),
            TextNode("link at the end.", TextType.LINK, "https://www.youtube.com"),
            ]
        )

    def test_initial_link(self):
        node = TextNode("[This is a link](https://www.google.com) followed by some text.", TextType.TEXT)
        newnodes = split_nodes_link([node])
        self.assertEqual(newnodes, [
            TextNode("This is a link", TextType.LINK, "https://www.google.com"),
            TextNode(" followed by some text.", TextType.TEXT),
            ]
        )


class TestAll(unittest.TestCase):
    def test_links_images(self):
        node = TextNode("This is some text with an image ![A bear in a lake](https://tinyurl.com/5ajzmkmd) and [a link.](https://www.google.com)", TextType.TEXT)
        newnodes = split_nodes_image([node])
        newnodes = split_nodes_link(newnodes)
        self.assertEqual(newnodes, [
            TextNode("This is some text with an image ", TextType.TEXT),
            TextNode("A bear in a lake", TextType.IMAGE, "https://tinyurl.com/5ajzmkmd"),
            TextNode(" and ", TextType.TEXT),
            TextNode("a link.", TextType.LINK, "https://www.google.com"),
            ]
        )

    def test_nothing(self):
        node = TextNode("This is some text with no images or links.", TextType.TEXT)
        newnodes = split_nodes_image([node])
        newnodes = split_nodes_link(newnodes)
        self.assertEqual(newnodes, [TextNode("This is some text with no images or links.", TextType.TEXT)])

    def test_another_nodes(self):
        nodes = [
            TextNode("bold text", TextType.BOLD),
            TextNode("italic text", TextType.ITALIC), 
            TextNode("code text", TextType.CODE),
        ]
        newnodes = split_nodes_image(nodes)
        newnodes = split_nodes_link(newnodes)
        self.assertEqual(newnodes, nodes)

class TestTextToTextNodes(unittest.TestCase):
    def test_one_with_everything(self):
        text = "This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)"
        nodes = text_to_textnodes(text)
        self.assertEqual(nodes, [
            TextNode("This is ", TextType.TEXT),
            TextNode("text", TextType.BOLD),
            TextNode(" with an ", TextType.TEXT),
            TextNode("italic", TextType.ITALIC),
            TextNode(" word and a ", TextType.TEXT),
            TextNode("code block", TextType.CODE),
            TextNode(" and an ", TextType.TEXT),
            TextNode("obi wan image", TextType.IMAGE, "https://i.imgur.com/fJRm4Vk.jpeg"),
            TextNode(" and a ", TextType.TEXT),
            TextNode("link", TextType.LINK, "https://boot.dev"),
        ])

    def test_many_bold(self):
        text = "This is text with two **bold** words **and** multiple **words bolded.**"
        nodes = text_to_textnodes(text)
        self.assertEqual(nodes, [
            TextNode("This is text with two ", TextType.TEXT),
            TextNode("bold", TextType.BOLD),
            TextNode(" words ", TextType.TEXT),
            TextNode("and", TextType.BOLD),
            TextNode(" multiple ", TextType.TEXT),
            TextNode("words bolded.", TextType.BOLD),
            ])

    def test_start_end(self):
        text = "**Bold** start and italic _end_"
        nodes = text_to_textnodes(text)
        self.assertEqual(nodes, [
            TextNode("Bold", TextType.BOLD),
            TextNode(" start and italic ", TextType.TEXT),
            TextNode("end", TextType.ITALIC),
            ])

    def test_empty(self):
        text = ""
        nodes = text_to_textnodes(text)
        self.assertEqual(nodes, [])

    def test_invalid(self):
        text = "this is **broken"
        self.assertRaises(ValueError, text_to_textnodes, text)

if __name__ == "__main__":
    unittest.main()

