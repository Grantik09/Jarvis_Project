from PyPDF2 import PdfReader


def read_pdf(path):

    try:

        reader = PdfReader(path)

        text = ""

        for page in reader.pages:

            text += page.extract_text()

        return text[:3000]

    except Exception as e:

        return str(e)