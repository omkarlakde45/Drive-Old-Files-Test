
import os
from pypdf import PdfReader

folder = "downloads"

for filename in os.listdir(folder):
    if filename.lower().endswith(".pdf"):
        path = os.path.join(folder, filename)

        print("\nPDF file:", filename)

        try:
            reader = PdfReader(path)

            print("Total pages:", len(reader.pages))

            for page_number, page in enumerate(reader.pages, start=1):
                text = page.extract_text() or ""

                print(f"\n--- Page {page_number} ---")
                print(text[:3000])

        except Exception as error:
            print("Could not read PDF:", error)
