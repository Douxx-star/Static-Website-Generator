import unittest
from htmlnode import HTMLNode, LeafNode, ParentNode
from block_markdown import markdown_to_html_node, text_to_children
from textnode import text_node_to_html_node


class TestHTMLNode(unittest.TestCase):
    def test_props_to_html(self):
        node = HTMLNode("h1", "This is my webpage", None, {"href":"www.hispania.com"})
        self.assertEqual(node.props_to_html(), ' href="www.hispania.com"')

    def test_empty_props(self):
        node = HTMLNode("h1", "This is my webpage", None, {})
        self.assertEqual(node.props_to_html(), "")

    def test_none_props(self):
        node = HTMLNode("h1", "This is my webpage", None, None)
        self.assertEqual(node.props_to_html(), "")

    def test_leaf_to_html_h1(self):
        node = LeafNode("h1", "This is Sparta!", {"href":"www.300.com"})
        self.assertEqual(node.to_html(), '<h1 href="www.300.com">This is Sparta!</h1>')

    def test_leaf_empty_props(self):
        node = LeafNode("p", "Hasta la vista, baby.", {})
        self.assertEqual(node.to_html(), '<p>Hasta la vista, baby.</p>')

    def test_leaf_empty_tag(self):
        node = LeafNode("head", "", {"href":"www.300.com"})
        self.assertEqual(node.to_html(), '<head href="www.300.com"></head>')

    def test_leaf_none_tag(self):
        node = LeafNode(None, "Murphy", {"href":"www.300.com"})
        self.assertEqual(node.to_html(), 'Murphy')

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

    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )


    def test_codeblock(self):
        md = """
 ```
This is text that _should_ remain
the **same** even with inline stuff
```
"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )

if __name__ == "__main__":
    unittest.main()
