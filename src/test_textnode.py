import unittest

from textnode import TextNode, TextType, text_node_to_html_node
from utils import *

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

    def test_split_images(self):
        images_node1 = TextNode(
            "Some text and ![an image](http://image.url) and ![another image](http://wow.com) and maybe ![yet another image.](http://cool.beans)",
            TextType.TEXT,
            )
        expected1 =[
            TextNode("Some text and ", TextType.TEXT),
            TextNode("an image", TextType.IMAGE, "http://image.url"),
            TextNode(" and ", TextType.TEXT),
            TextNode("another image", TextType.IMAGE, "http://wow.com"),
            TextNode(" and maybe ", TextType.TEXT),
            TextNode("yet another image.", TextType.IMAGE, "http://cool.beans"),
        ]
        self.assertListEqual(split_nodes_image([images_node1]), expected1)

        images_node2 = TextNode(
            "Some text and ![an image](http://image.url) and ![another image](http://wow.com) and maybe ![yet another image](http://cool.beans) with some plaintext after.",
            TextType.TEXT,
            )
        expected2 =[
            TextNode("Some text and ", TextType.TEXT),
            TextNode("an image", TextType.IMAGE, "http://image.url"),
            TextNode(" and ", TextType.TEXT),
            TextNode("another image", TextType.IMAGE, "http://wow.com"),
            TextNode(" and maybe ", TextType.TEXT),
            TextNode("yet another image", TextType.IMAGE, "http://cool.beans"),
            TextNode(" with some plaintext after.", TextType.TEXT),
        ]

        self.assertListEqual(split_nodes_image([images_node2]), expected2)

        expected3 = expected1 + expected2
        images_node3 = [images_node1, images_node2]
        self.assertListEqual(split_nodes_image(images_node3), expected3)

        self.assertListEqual(
            split_nodes_image([TextNode("This node has no images.", TextType.TEXT)]),
            [TextNode("This node has no images.", TextType.TEXT)]
        )
        
        self.assertListEqual(
            split_nodes_image(
                [
                    TextNode("This node has no images.", TextType.TEXT),
                    TextNode("image", TextType.IMAGE, "image.url"),
                    TextNode("bold text with ![image](url)", TextType.BOLD),
                ]
            ),
            [
                TextNode("This node has no images.", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "image.url"),
                TextNode("bold text with ![image](url)", TextType.BOLD),
            ]
        )

        mixed_node = TextNode(
            "Some text and ![an image](http://image.url) and [a link](http://wow.com) and maybe ![another image](http://cool.beans) with some plaintext after.",
            TextType.TEXT,
            )
        mixed_expected =[
            TextNode("Some text and ", TextType.TEXT),
            TextNode("an image", TextType.IMAGE, "http://image.url"),
            TextNode(" and [a link](http://wow.com) and maybe ", TextType.TEXT),
            TextNode("another image", TextType.IMAGE, "http://cool.beans"),
            TextNode(" with some plaintext after.", TextType.TEXT),
        ]

        self.assertListEqual(split_nodes_image([mixed_node]), mixed_expected)

    def test_split_links(self):
        links_node1 = TextNode(
            "Some text and [a link](http://link.url) and [another link](http://wow.com) and maybe [yet another link.](http://cool.beans)",
            TextType.TEXT,
            )
        expected1 =[
            TextNode("Some text and ", TextType.TEXT),
            TextNode("a link", TextType.LINK, "http://link.url"),
            TextNode(" and ", TextType.TEXT),
            TextNode("another link", TextType.LINK, "http://wow.com"),
            TextNode(" and maybe ", TextType.TEXT),
            TextNode("yet another link.", TextType.LINK, "http://cool.beans"),
        ]
        self.assertListEqual(split_nodes_link([links_node1]), expected1)

        links_node2 = TextNode(
            "Some text and [a link](http://link.url) and [another link](http://wow.com) and maybe [yet another link](http://cool.beans) with some plaintext after.",
            TextType.TEXT,
            )
        expected2 =[
            TextNode("Some text and ", TextType.TEXT),
            TextNode("a link", TextType.LINK, "http://link.url"),
            TextNode(" and ", TextType.TEXT),
            TextNode("another link", TextType.LINK, "http://wow.com"),
            TextNode(" and maybe ", TextType.TEXT),
            TextNode("yet another link", TextType.LINK, "http://cool.beans"),
            TextNode(" with some plaintext after.", TextType.TEXT),
        ]
        self.assertListEqual(split_nodes_link([links_node2]), expected2)

        expected3 = expected1 + expected2
        links_node3 = [links_node1, links_node2]
        self.assertListEqual(split_nodes_link(links_node3), expected3)

        self.assertListEqual(
            split_nodes_link([TextNode("This node has no links.", TextType.TEXT)]),
            [TextNode("This node has no links.", TextType.TEXT)]
        )
        
        self.assertListEqual(
            split_nodes_link(
                [
                    TextNode("This node has no links.", TextType.TEXT),
                    TextNode("link", TextType.LINK, "link.url"),
                    TextNode("bold text with [link](url)", TextType.BOLD),
                ]
            ),
            [
                TextNode("This node has no links.", TextType.TEXT),
                TextNode("link", TextType.LINK, "link.url"),
                TextNode("bold text with [link](url)", TextType.BOLD),
            ]
        )

        mixed_node = TextNode(
            "Some text and ![an image](http://image.url) and [a link](http://wow.com) and maybe ![another image](http://cool.beans) with some plaintext after.",
            TextType.TEXT,
            )
        mixed_expected =[
            TextNode("Some text and ![an image](http://image.url) and ", TextType.TEXT),
            TextNode("a link", TextType.LINK, "http://wow.com"),
            TextNode(" and maybe ![another image](http://cool.beans) with some plaintext after.", TextType.TEXT),
        ]

        self.assertListEqual(split_nodes_link([mixed_node]), mixed_expected)
    
    def test_textnodes(self):
        test_string = "This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)"
        expected = [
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
        ]
        self.assertListEqual(text_to_textnodes(test_string), expected)

    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line



- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ]
        )
    
    def test_block_to_blocktype(self):
        """
        # Header 1

        ## Header 2

        This is another paragraph with _italic_ text and `code` here
        This is the same paragraph on a new line

        > This is a quote block
        > that has two lines

        ```
        this is a code block
        with nefarious code in it
        ```

        - This is a list
        - with items

        1. this list
        2. is ordered
        3. from 1 to 3
        """
        clean_header = "# Header 1"
        clean_quote = "> This is a quote block\n> that has two lines"
        clean_code = "```\nthis is a code block\nwith all sorts of nefarious code\n```"
        clean_ulist = "- This is a list\n- with multiple items"
        clean_olist = "1. this list\n2. is ordered\n3. from 1 to 3"
        clean_para = "this is just a regular ol' paragraph\nit can have new lines but it's nothing special"
        
        self.assertEqual(block_to_block_type(clean_header), BlockType.HEAD)
        self.assertEqual(block_to_block_type(clean_quote), BlockType.QUOTE)
        self.assertEqual(block_to_block_type(clean_code), BlockType.CODE)
        self.assertEqual(block_to_block_type(clean_ulist), BlockType.ULIST)
        self.assertEqual(block_to_block_type(clean_olist), BlockType.OLIST)
        self.assertEqual(block_to_block_type(clean_para), BlockType.PARA)

        bad_header = "# Header 1\n# Header 2"
        bad_quote = "> This is a quote block\nthat has two lines"
        bad_code = "```\nthis is a code block\nwith all sorts of nefarious code\n`"
        bad_ulist_1 = "- This is a list\nwith multiple items"
        bad_ulist_2 = "- This is a list\n-with multiple items"
        bad_olist_1 = "1. this list\na. is ordered\n3. from 1 to 3"
        bad_olist_2 = "1. this list\n3. is ordered\n2. from 1 to 3"
        
        with self.assertRaises(Exception) as header_context:
            bad_header_test = block_to_block_type(bad_header)
        self.assertTrue("misformatted header - expecting 0 new lines in block but seeing 1 instead" in str(header_context.exception))

        with self.assertRaises(Exception) as quote_context:
            bad_quote_test = block_to_block_type(bad_quote)
        self.assertTrue("misformatted quote block - expecting '> ' at start of each line" in str(quote_context.exception))

        self.assertNotEqual(block_to_block_type(bad_code), BlockType.CODE)

        with self.assertRaises(Exception) as ulist1_context:
            bad_ulist_test = block_to_block_type(bad_ulist_1)
        self.assertTrue("misformatted unordered list - expecting '- ' at start of each line" in str(ulist1_context.exception))

        with self.assertRaises(Exception) as ulist2_context:
            bad_ulist_test = block_to_block_type(bad_ulist_2)
        self.assertTrue("misformatted unordered list - expecting '- ' at start of each line" in str(ulist2_context.exception))

        with self.assertRaises(Exception) as olist1_context:
            bad_olist_test = block_to_block_type(bad_olist_1)
        self.assertTrue("misformatted ordered list - expecting '[digit]. ' at start of each line, instead seeing 'a'" in str(olist1_context.exception))

        with self.assertRaises(Exception) as olist2_context:
            bad_olist_test = block_to_block_type(bad_olist_2)
        self.assertTrue("list order incorrect, expecting '2' but instead seeing '3'" in str(olist2_context.exception))

if __name__ == "__main__":
    unittest.main()