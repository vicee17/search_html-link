import unittest
from hyperlinkExtractor import extract_hyperlinks

class TestHyperlinkExtractor(unittest.TestCase):

    def test_simple_double_quotes(self):
        html = '<a href="https://example.com">Example</a>'
        self.assertEqual(extract_hyperlinks(html), ["https://example.com"])

    def test_simple_single_quotes(self):
        html = "<a href='https://example.org'>Example</a>"
        self.assertEqual(extract_hyperlinks(html), ["https://example.org"])

    def test_no_quotes(self):
        html = "<a href=https://example.net>Example</a>"
        self.assertEqual(extract_hyperlinks(html), ["https://example.net"])

    def test_multiple_links(self):
        html = """
        <a href="https://site1.com">Site 1</a>
        <a href='https://site2.com'>Site 2</a>
        <a href=https://site3.com>Site 3</a>
        """
        expected = ["https://site1.com", "https://site2.com", "https://site3.com"]
        self.assertEqual(extract_hyperlinks(html), expected)

    def test_case_insensitive(self):
        html = '<A HREF="https://example.com">Example</A>'
        self.assertEqual(extract_hyperlinks(html), ["https://example.com"])

    def test_with_other_attributes(self):
        html = '<a class="btn" id="link1" href="https://example.com">Click</a>'
        self.assertEqual(extract_hyperlinks(html), ["https://example.com"])

    def test_no_links(self):
        html = "<p>No links here</p>"
        self.assertEqual(extract_hyperlinks(html), [])

    def test_empty_href(self):
        html = '<a href="">Empty</a>'
        self.assertEqual(extract_hyperlinks(html), [""])

    def test_relative_links(self):
        html = '<a href="/page.html">Relative</a>'
        self.assertEqual(extract_hyperlinks(html), ["/page.html"])

    def test_malformed_html(self):
        html = '<a href="https://example.com">Unclosed tag'
        self.assertEqual(extract_hyperlinks(html), ["https://example.com"])

if __name__ == "__main__":
    unittest.main()