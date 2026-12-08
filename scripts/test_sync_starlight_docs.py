"""Regression coverage for links to pages excluded from public sync."""
import unittest

from sync_starlight_docs import fix_relative_links


class PublicLinkTests(unittest.TestCase):
    def test_excluded_pages_keep_label_without_a_link(self):
        self.assertEqual(fix_relative_links('[OBID](../../obid/cli-and-mcp.md)'), 'OBID')
        self.assertEqual(fix_relative_links('[OBID](../obid/index.md#section)'), 'OBID')

    def test_public_external_and_fenced_links_are_preserved(self):
        self.assertEqual(fix_relative_links('[Public](../prisma/index.md)'), '[Public](../prisma/)')
        self.assertEqual(fix_relative_links('[External](https://example.org/obid/)'), '[External](https://example.org/obid/)')
        text = '```\n[OBID](../obid/example.md)\n```'
        self.assertEqual(fix_relative_links(text), text)


if __name__ == '__main__':
    unittest.main()
