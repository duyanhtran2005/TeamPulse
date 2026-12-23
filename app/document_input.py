"""Extract bounded text from uploaded documents without writing user files."""
from io import BytesIO
from pathlib import Path
from xml.etree import ElementTree
from zipfile import ZipFile

DOCUMENT_TYPES = {".pdf", ".docx"}
MAX_DOCUMENT_BYTES = 5 * 1024 * 1024
MAX_DOCUMENT_UPLOAD = 8 * 1024 * 1024


class DocumentError(Exception):
    def __init__(self, message, status=422):
        super().__init__(message)
        self.status = status


def document_text(name, body, max_chars):
    extension = Path(name).suffix.lower()
    try:
        if extension == ".pdf":
            text = pdf_text(body, max_chars)
        elif extension == ".docx":
            text = docx_text(body)
        else:
            text = body.decode("utf-8-sig")
    except DocumentError:
        raise
    except Exception:
        raise DocumentError("Không đọc được tài liệu. Hãy kiểm tra định dạng hoặc xuất lại tệp.") from None
    text = text.strip()
    if not text or "\x00" in text:
        raise DocumentError("Tài liệu chưa có văn bản đọc được. PDF dạng ảnh cần OCR trước khi tải lên.")
    if len(text) > max_chars:
        raise DocumentError(f"Nội dung trích xuất vượt {max_chars:,} ký tự. Hãy chọn phần đề bài cần phân tích.", 413)
    return text


def pdf_text(body, max_chars):
    try:
        from pypdf import PdfReader
    except ImportError:
        raise DocumentError("Máy chủ cần cài pypdf. Chạy python -m pip install -r requirements.txt trong app.", 503) from None
    reader = PdfReader(BytesIO(body))
    if reader.is_encrypted:
        raise DocumentError("PDF có mật khẩu. Hãy tải bản PDF đã bỏ mật khẩu.")
    if len(reader.pages) > 100:
        raise DocumentError("PDF tối đa 100 trang. Hãy chọn các trang đề bài cần phân tích.", 413)
    parts, length = [], 0
    for page in reader.pages:
        part = page.extract_text() or ""
        length += len(part) + 1
        if length > max_chars:
            raise DocumentError("Văn bản PDF vượt giới hạn. Hãy chọn phần đề bài cần phân tích.", 413)
        parts.append(part)
    return "\n".join(parts)


def docx_text(body):
    namespace = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
    with ZipFile(BytesIO(body)) as archive:
        entries = archive.infolist()
        if len(entries) > 2000 or sum(entry.file_size for entry in entries) > 20 * 1024 * 1024:
            raise DocumentError("Tệp Word có dữ liệu giải nén quá lớn.", 413)
        entry = archive.getinfo("word/document.xml")
        if entry.file_size > 4 * 1024 * 1024:
            raise DocumentError("Nội dung Word quá lớn.", 413)
        xml = archive.read(entry)
        if b"<!DOCTYPE" in xml or b"<!ENTITY" in xml:
            raise DocumentError("Tệp Word có cấu trúc XML không được hỗ trợ.")
        root = ElementTree.fromstring(xml)
        return "\n".join(
            "".join(node.text or "" for node in paragraph.findall(".//w:t", namespace))
            for paragraph in root.findall(".//w:p", namespace))
