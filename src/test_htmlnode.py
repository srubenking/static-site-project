import unittest

from htmlnode import HTMLNode, LeafNode, ParentNode

class TestHTMLNode(unittest.TestCase):
    def test_eq(self):
        test_props = {"href": "https://boot.dev", "target": "_blank"}
        node = HTMLNode(props=test_props)
        node2 = HTMLNode(props=test_props)
        self.assertEqual(node, node2)

        node3 = HTMLNode(props={"href": "https://boot.dev", "target": "_blank"})
        node4 = HTMLNode(props={"href": "https://google.com", "target": "_blank"})
        self.assertNotEqual(node3, node4)

        node5 = HTMLNode(props={})
        node6 = HTMLNode()
        self.assertNotEqual(node5, node6)

        node7 = HTMLNode(tag="p")
        node8 = HTMLNode()
        self.assertNotEqual(node7, node8)
    
    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

        node2 = LeafNode("a", "Click me!", {"href": "https://www.google.com"})
        self.assertEqual(node2.to_html(), '<a href="https://www.google.com">Click me!</a>')

        self.assertNotEqual(node, node2)
    
    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

        children = [LeafNode("b", "a bold child"), LeafNode("i", "an italic child")]
        parent = ParentNode("a", children, {"href": "boot.dev"})
        self.assertEqual(parent.to_html(), '<a href="boot.dev"><b>a bold child</b><i>an italic child</i></a>')

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )

if __name__ == "__main__":
    unittest.main()