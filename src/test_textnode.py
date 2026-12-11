import unittest
import re
from textnode import TextNode, TextType, text_node_to_html_node
from inline_markdown import split_nodes_delimiter, split_nodes_image, extract_markdown_images, extract_markdown_links


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_not_eq(self):
        node = TextNode("hola", TextType.ITALIC)
        node2 = TextNode("adios", TextType.ITALIC)
        self.assertNotEqual(node, node2)

    def test_eq_url(self):
        node = TextNode("hola", TextType.LINK, "www.spain.com")
        node2 = TextNode("adios", TextType.IMAGE, "www.spain.com")
        self.assertEqual(node.url, node2.url)

    def test_not_eq_text(self):
        node = TextNode("Bueno", TextType.LINK)
        node2 = TextNode("Mejor", TextType.IMAGE, "www.spain.com")
        self.assertNotEqual(node.text, node2.text)

    def test_text(self):
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")

    def test_no_closing_delimiter(self):
        old_nodes = [TextNode("This is a **text node", TextType.TEXT)]
        with self.assertRaises(Exception):
            split_nodes_delimiter(old_nodes, "**", TextType.BOLD)

    def test_bold_delimiter(self):
        old_nodes = [TextNode("This is a **text** node", TextType.TEXT)]
        new_nodes = split_nodes_delimiter(old_nodes, "**", TextType.BOLD)
        expected = [TextNode("This is a ", TextType.TEXT),
                    TextNode("text", TextType.BOLD),
                    TextNode(" node", TextType.TEXT)]
        self.assertEqual(new_nodes, expected)

    def test_italic_delimiter(self):
        old_nodes = [TextNode("This is a _text_ node", TextType.TEXT)]
        new_nodes = split_nodes_delimiter(old_nodes, "_", TextType.ITALIC)
        expected = [TextNode("This is a ", TextType.TEXT),
                    TextNode("text", TextType.ITALIC),
                    TextNode(" node", TextType.TEXT)]
        self.assertEqual(new_nodes, expected)

    def test_code_delimiter(self):
        old_nodes = [TextNode("This is a `text` node", TextType.TEXT)]
        new_nodes = split_nodes_delimiter(old_nodes, "`", TextType.CODE)
        expected = [TextNode("This is a ", TextType.TEXT),
                    TextNode("text", TextType.CODE),
                    TextNode(" node", TextType.TEXT)]
        self.assertEqual(new_nodes, expected)

    def test_extract_markdown_images(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)

    def test_split_images(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.TEXT),
                TextNode("second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"),
            ],
            new_nodes,
        )
if __name__ == "__main__":
    unittest.main()
