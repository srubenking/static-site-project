import unittest

from markdown_blocks import *

class TestMarkdownBlocks(unittest.TestCase):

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