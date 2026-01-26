import unittest

from markdown_conversion import markdown_to_html_node, extract_title

class TestMarkdownConversion(unittest.TestCase):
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
    
    def test_title(self):
        text1 = """
# Title with no trailing spaces
and some other body text
"""
        text2 = """
# Title with trailing spaces     
and some other body text
"""
        text3 = """
# Title #1
other text
# Title #2
"""
        text4 = "this text is missing a title altogether"

        extraction1 = extract_title(text1)
        extraction2 = extract_title(text2)
        extraction3 = extract_title(text3)

        self.assertEqual(extraction1, "Title with no trailing spaces")
        self.assertEqual(extraction2, "Title with trailing spaces")
        self.assertEqual(extraction3, "Title #1")
        
        exception = "Error: Missing h1 header for title"
        with self.assertRaises(Exception) as missing_header_context:
            bad_extraction4 = extract_title(text4)
        self.assertTrue(exception in str(missing_header_context.exception))
        

if __name__ == "__main__":
    unittest.main()