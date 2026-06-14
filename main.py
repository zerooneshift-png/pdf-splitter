"""
PDF Splitter - Split PDFs into separate pages or ranges.
"""
import os
import sys
import PyPDF2

class PDFSplitter:
    def __init__(self, filepath: str):
        self.filepath = filepath
        self.reader = PyPDF2.PdfReader(filepath)
        self.total_pages = len(self.reader.pages)

    def split_all(self, output_dir: str = "split_output"):
        os.makedirs(output_dir, exist_ok=True)
        for i, page in enumerate(self.reader.pages):
            writer = PyPDF2.PdfWriter()
            writer.add_page(page)
            out = os.path.join(output_dir, f"page_{i+1:03d}.pdf")
            with open(out, "wb") as f:
                writer.write(f)
        print(f"Split {self.total_pages} pages into {output_dir}/")

    def split_range(self, start: int, end: int, output: str = "range.pdf"):
        writer = PyPDF2.PdfWriter()
        for i in range(start - 1, min(end, self.total_pages)):
            writer.add_page(self.reader.pages[i])
        with open(output, "wb") as f:
            writer.write(f)
        print(f"Pages {start}-{end} saved to {output}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python main.py input.pdf")
        sys.exit(1)
    splitter = PDFSplitter(sys.argv[1])
    splitter.split_all()
