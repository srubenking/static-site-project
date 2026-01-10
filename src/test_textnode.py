import unittest

from textnode import TextNode, TextType, text_node_to_html_node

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


if __name__ == "__main__":
    unittest.main()