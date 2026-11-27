# importing required modules
from pydoc import text

from pypdf import PdfReader

# creating a pdf reader object
reader = PdfReader('Import Report CODIS.pdf')

# printing number of pages in pdf file
print(len(reader.pages))

key_word = 'Elimination, Known'

final_text = ''

# getting a specific page from the pdf file
for page in reader.pages:
    # extracting text from page
    full_text = page.extract_text(
        mode='text', layout_mode_space_vertically=True)

    text_array = full_text.split('\n')

    for text in text_array:
        if key_word in text:
            final_text += text.replace(key_word, '').replace('.', '') + '\n'

    # print(full_text)
    # print(text_array)

print(final_text)
