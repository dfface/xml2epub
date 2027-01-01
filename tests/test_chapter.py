import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import xml2epub


class ChapterWhitespaceTests(unittest.TestCase):
    def test_inline_spacing_survives_epub_export(self):
        paragraph = '<p><b>L</b>a <em>litanie</em> continue.</p>'
        modes = (False, True)
        with TemporaryDirectory() as directory:
            book = xml2epub.Epub('Test', epub_dir=Path(directory) / 'book', toc_location=None)
            for strict in modes:
                chapter = xml2epub.create_chapter_from_string(paragraph, strict=strict)
                book.add_chapter(chapter)

            with ZipFile(book.create_epub(directory)) as epub:
                for index, strict in enumerate(modes):
                    with self.subTest(strict=strict):
                        xhtml = epub.read(f'OEBPS/{index}.xhtml').decode('utf-8')
                        self.assertIn(paragraph, xhtml)

    def test_preserves_authored_whitespace_between_inline_tags(self):
        paragraph = '<p><b>One</b> <i>two</i>\nthree</p>'
        chapter = xml2epub.create_chapter_from_string(paragraph, strict=False)
        self.assertIn(paragraph, chapter.content)
