import unittest

from textnode import TextNode, TextType, text_node_to_html_node
from utils import split_nodes_delimiter, extract_markdown_images, extract_markdown_links

class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

        node3 = TextNode("This is a text node", TextType.BOLD)
        node4 = TextNode("This is not a text node", TextType.BOLD)
        self.assertNotEqual(node3, node4)

        node5 = TextNode("This is a text node", TextType.ITALIC)
        node6 = TextNode("This is a text node", TextType.BOLD)
        self.assertNotEqual(node5, node6)

        node7 = TextNode("This is a text node", TextType.BOLD, url="boot.dev")
        node8 = TextNode("This is a text node", TextType.BOLD)
        self.assertNotEqual(node7, node8)
    
    def test_text(self):
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")

        bold_node = TextNode("This is a bold text node", TextType.BOLD)
        bold_html = text_node_to_html_node(bold_node)
        self.assertEqual(bold_html.tag, "b")
        self.assertEqual(bold_html.to_html(), "<b>This is a bold text node</b>")

        link_node = TextNode("Click here!", TextType.LINK, url="boot.dev")
        link_html = text_node_to_html_node(link_node)
        self.assertEqual(link_html.to_html(), '<a href="boot.dev">Click here!</a>')
    
    def test_split(self):
        test_nodes = [
            TextNode("This is some **bold** text.", TextType.TEXT),
            TextNode("This is some **multiword bold** text.", TextType.TEXT),
            TextNode("This is some _italic_ text.", TextType.TEXT),
        ]
        bold_nodes = split_nodes_delimiter(test_nodes, "**", TextType.BOLD)
        self.assertEqual(bold_nodes, [
            TextNode("This is some ", TextType.TEXT),
            TextNode("bold", TextType.BOLD),
            TextNode(" text.", TextType.TEXT),
            TextNode("This is some ", TextType.TEXT),
            TextNode("multiword bold", TextType.BOLD),
            TextNode(" text.", TextType.TEXT),
            TextNode("This is some _italic_ text.", TextType.TEXT)
        ])
        italic_nodes = split_nodes_delimiter(bold_nodes, "_", TextType.ITALIC)
        self.assertEqual(italic_nodes, [
            TextNode("This is some ", TextType.TEXT),
            TextNode("bold", TextType.BOLD),
            TextNode(" text.", TextType.TEXT),
            TextNode("This is some ", TextType.TEXT),
            TextNode("multiword bold", TextType.BOLD),
            TextNode(" text.", TextType.TEXT),
            TextNode("This is some ", TextType.TEXT),
            TextNode("italic", TextType.ITALIC),
            TextNode(" text.", TextType.TEXT),
        ])

        with self.assertRaises(Exception) as context:
            # missing closing delimiter example
            bad_test = split_nodes_delimiter([TextNode("Where is the **closing delimiter?", TextType.TEXT)], "**", TextType.BOLD)
        self.assertTrue("invalid markdown syntax, closing delimiter not found" in str(context.exception))

    def test_extract_markdown_images(self):
        test_text = (
            "This is text with a ![rick roll](https://i.imgur.com/aKaOqIh.gif) and ![obi wan](https://i.imgur.com/fJRm4Vk.jpeg)."
            "This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)."
        )
        matches = extract_markdown_images(test_text)
        expected = [("rick roll", "https://i.imgur.com/aKaOqIh.gif"), ("obi wan", "https://i.imgur.com/fJRm4Vk.jpeg")]

        self.assertListEqual(matches, expected)

    def test_extract_markdown_links(self):
        test_text = (
            "This is text with a ![rick roll](https://i.imgur.com/aKaOqIh.gif) and ![obi wan](https://i.imgur.com/fJRm4Vk.jpeg)."
            "This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)."
        )
        matches = extract_markdown_links(test_text)
        expected = [("to boot dev", "https://www.boot.dev"), ("to youtube", "https://www.youtube.com/@bootdotdev")]

        self.assertListEqual(matches, expected)

if __name__ == "__main__":
    unittest.main()