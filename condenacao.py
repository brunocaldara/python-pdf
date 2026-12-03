# importing required modules
from pydoc import text

from pypdf import PdfReader

reader = PdfReader('teste.pdf')

for page in reader.pages:
    # extracting text from page
    full_text = page.extract_text(
        mode='text', layout_mode_space_vertically=True)
    print(full_text)
