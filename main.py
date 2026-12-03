# importing required modules
from pydoc import text

from pypdf import PdfReader


def contains_substring(array, target, case_sensitive=False):
    """
    Check if any string in 'array' is a substring of 'target'.

    :param array: list of strings to check
    :param target: string to search within
    :param case_sensitive: whether to match case exactly
    :return: True if any substring found, False otherwise
    """
    # Validate inputs
    if not isinstance(array, list) or not all(isinstance(item, str) for item in array):
        raise ValueError("array must be a list of strings")
    if not isinstance(target, str):
        raise ValueError("target must be a string")

    # Adjust case if needed
    if not case_sensitive:
        array = [item.lower() for item in array]
        target = target.lower()

    # Check for substring presence
    return any(item in target for item in array)


# creating a pdf reader object
# reader = PdfReader('Import Report CODIS.pdf')
# reader = PdfReader('265.26 SUSPECT.pdf')
reader = PdfReader('C920UW9B.pdf')

# printing number of pages in pdf file
# print(len(reader.pages))

key_words = ['Convicted Offender', 'Suspect, Known', 'Legal']

final_text = ''

# getting a specific page from the pdf file
for page in reader.pages:
    # extracting text from page
    full_text = page.extract_text(
        mode='text', layout_mode_space_vertically=True)

    text_array = full_text.split('\n')

    for text in text_array:
        if contains_substring(key_words, text):
            test = text.replace('.', '')
            test = test.split(' ')
            final_text += test[0] + '\n'

    # print(full_text)
    # print(text_array)

print(final_text)
