import base64
from io import BytesIO
from pathlib import Path
import sys
import unittest
from xml.sax.saxutils import escape
from zipfile import ZipFile

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from document_input import DocumentError, document_text
from integrations import MAX_AI_CHARS
from pypdf import PdfWriter
from pypdf.generic import DecodedStreamObject, DictionaryObject, NameObject
import server


def word_file(text):
    stream = BytesIO()
    with ZipFile(stream, "w") as archive:
        archive.writestr("word/document.xml",
                        '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
                        '<w:body><w:p><w:r><w:t>' + escape(text) +
                        '</w:t></w:r></w:p><w:tbl><w:tr><w:tc><w:p><w:r><w:t>Phần bảng</w:t>'
                        '</w:r></w:p></w:tc></w:tr></w:tbl></w:body></w:document>')
    return stream.getvalue()


def pdf_file(text=None):
    writer = PdfWriter()
    page = writer.add_blank_page(width=200, height=200)
    if text:
        font = DictionaryObject({NameObject("/Type"): NameObject("/Font"),
                                 NameObject("/Subtype"): NameObject("/Type1"),
                                 NameObject("/BaseFont"): NameObject("/Helvetica")})
        page[NameObject("/Resources")] = DictionaryObject({
            NameObject("/Font"): DictionaryObject({NameObject("/F1"): writer._add_object(font)})})
        content = DecodedStreamObject()
        content.set_data(f"BT /F1 12 Tf 10 100 Td ({text}) Tj ET".encode("ascii"))
        page[NameObject("/Contents")] = writer._add_object(content)
    stream = BytesIO()
    writer.write(stream)
    return stream.getvalue()


class DocumentTests(unittest.TestCase):
    def test_word_unicode_and_table_through_suggestion(self):
        text = "Đề bài nhóm 4 người, xây dựng hệ thống phân tích cảm xúc."
        body = word_file(text)
        request = server.suggestion({"files": [{"name": "De bai.DOCX",
                                               "body": base64.b64encode(body).decode()}]})
        self.assertIn(text, request.documents[0]["text"])
        self.assertIn("Phần bảng", request.documents[0]["text"])

    def test_pdf_through_suggestion(self):
        body = pdf_file("Social Sentiment Tracker assignment")
        request = server.suggestion({"files": [{"name": "assignment.pdf",
                                               "body": base64.b64encode(body).decode()}]})
        self.assertIn("Social Sentiment Tracker", request.documents[0]["text"])

    def test_mixed_documents_and_folder(self):
        files = [{"name": "note.txt", "body": base64.b64encode(b"Project requirements").decode()},
                 {"name": "assignment.docx", "body": base64.b64encode(word_file("Yêu cầu phân tích dữ liệu")).decode()}]
        self.assertEqual(len(server.suggestion({"files": files}).documents), 2)
        project = server.suggestion({"project": True, "files": [
            {"path": "docs/assignment.docx", "body": files[1]["body"]}]})
        self.assertIn("Yêu cầu", project.documents[0]["text"])

    def test_blank_corrupt_encrypted_and_long(self):
        for name, body in [("blank.pdf", pdf_file()), ("bad.pdf", b"bad"),
                           ("bad.docx", b"bad"), ("empty.txt", b"")]:
            with self.subTest(name=name), self.assertRaises(DocumentError):
                document_text(name, body, MAX_AI_CHARS)
        with self.assertRaises(DocumentError) as raised:
            document_text("long.docx", word_file("a" * 1000), 100)
        self.assertEqual(raised.exception.status, 413)
        writer = PdfWriter()
        writer.add_blank_page(width=100, height=100)
        writer.encrypt("password")
        stream = BytesIO()
        writer.write(stream)
        with self.assertRaises(DocumentError):
            document_text("locked.pdf", stream.getvalue(), MAX_AI_CHARS)

    def test_combined_text_budget_and_legacy_word(self):
        body = base64.b64encode(("a" * 13000).encode()).decode()
        with self.assertRaises(server.Problem) as raised:
            server.suggestion({"files": [{"name": "a.txt", "body": body}, {"name": "b.txt", "body": body}]})
        self.assertEqual(raised.exception.status, 413)
        with self.assertRaises(server.Problem):
            server.suggestion({"files": [{"name": "legacy.doc", "body": base64.b64encode(b"data").decode()}]})


if __name__ == "__main__":
    unittest.main()
