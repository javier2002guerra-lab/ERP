from pathlib import Path
import sys
import textwrap


DEFAULT_SOURCE = Path("docs/technical_report.md")
DEFAULT_TARGET = Path("docs/technical_report.pdf")

PAGE_WIDTH = 595
PAGE_HEIGHT = 842
LEFT = 54
TOP = 795
BOTTOM = 54
FONT_SIZE = 11
LEADING = 15
MAX_CHARS = 88


def escape_pdf_text(value: str) -> str:
    return (
        value.replace("\\", "\\\\")
        .replace("(", "\\(")
        .replace(")", "\\)")
    )


def normalize_markdown(line: str) -> str:
    stripped = line.rstrip()
    stripped = stripped.replace("**", "")
    if stripped.startswith("# "):
        return stripped[2:].upper()
    if stripped.startswith("## "):
        return stripped[3:]
    if stripped.startswith("- "):
        return f"- {stripped[2:]}"
    return stripped


def build_lines(markdown_text: str) -> list[str]:
    lines: list[str] = []
    for raw_line in markdown_text.splitlines():
        line = normalize_markdown(raw_line)
        if not line:
            lines.append("")
            continue
        wrapped = textwrap.wrap(
            line,
            width=MAX_CHARS,
            break_long_words=False,
            break_on_hyphens=False,
        )
        lines.extend(wrapped or [""])
    return lines


def paginate(lines: list[str]) -> list[list[str]]:
    pages: list[list[str]] = []
    current: list[str] = []
    y = TOP
    for line in lines:
        if y < BOTTOM:
            pages.append(current)
            current = []
            y = TOP
        current.append(line)
        y -= LEADING
    if current:
        pages.append(current)
    return pages


def make_content_stream(page_lines: list[str]) -> bytes:
    y = TOP
    content = ["BT", f"/F1 {FONT_SIZE} Tf"]
    for line in page_lines:
        safe_line = escape_pdf_text(line)
        content.append(f"1 0 0 1 {LEFT} {y} Tm ({safe_line}) Tj")
        y -= LEADING
    content.append("ET")
    stream = "\n".join(content).encode("cp1252", errors="replace")
    return stream


def build_pdf(pages: list[list[str]]) -> bytes:
    objects: list[bytes] = []

    def add_object(data: bytes) -> int:
        objects.append(data)
        return len(objects)

    font_id = add_object(b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>")

    content_ids = []
    page_ids = []
    for page_lines in pages:
        stream = make_content_stream(page_lines)
        content_id = add_object(
            b"<< /Length "
            + str(len(stream)).encode("ascii")
            + b" >>\nstream\n"
            + stream
            + b"\nendstream"
        )
        content_ids.append(content_id)
        page_id = add_object(
            b"<< /Type /Page /Parent PAGES_REF /MediaBox [0 0 "
            + str(PAGE_WIDTH).encode("ascii")
            + b" "
            + str(PAGE_HEIGHT).encode("ascii")
            + b"] /Resources << /Font << /F1 "
            + f"{font_id} 0 R".encode("ascii")
            + b" >> >> /Contents "
            + f"{content_id} 0 R".encode("ascii")
            + b" >>"
        )
        page_ids.append(page_id)

    kids = " ".join(f"{page_id} 0 R" for page_id in page_ids).encode("ascii")
    pages_id = add_object(
        b"<< /Type /Pages /Count "
        + str(len(page_ids)).encode("ascii")
        + b" /Kids [ "
        + kids
        + b" ] >>"
    )

    catalog_id = add_object(
        b"<< /Type /Catalog /Pages " + f"{pages_id} 0 R".encode("ascii") + b" >>"
    )

    patched_objects = []
    for obj in objects:
        patched_objects.append(obj.replace(b"PAGES_REF", f"{pages_id} 0 R".encode("ascii")))

    pdf = bytearray(b"%PDF-1.4\n")
    offsets = [0]
    for index, obj in enumerate(patched_objects, start=1):
        offsets.append(len(pdf))
        pdf.extend(f"{index} 0 obj\n".encode("ascii"))
        pdf.extend(obj)
        pdf.extend(b"\nendobj\n")

    xref_start = len(pdf)
    pdf.extend(f"xref\n0 {len(patched_objects) + 1}\n".encode("ascii"))
    pdf.extend(b"0000000000 65535 f \n")
    for offset in offsets[1:]:
        pdf.extend(f"{offset:010d} 00000 n \n".encode("ascii"))
    pdf.extend(
        b"trailer\n<< /Size "
        + str(len(patched_objects) + 1).encode("ascii")
        + b" /Root "
        + f"{catalog_id} 0 R".encode("ascii")
        + b" >>\nstartxref\n"
        + str(xref_start).encode("ascii")
        + b"\n%%EOF"
    )
    return bytes(pdf)


def main() -> None:
    source = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_SOURCE
    target = Path(sys.argv[2]) if len(sys.argv) > 2 else DEFAULT_TARGET
    text = source.read_text(encoding="utf-8")
    lines = build_lines(text)
    pages = paginate(lines)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(build_pdf(pages))
    print(f"PDF generado en {target}")


if __name__ == "__main__":
    main()
