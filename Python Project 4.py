import PyPDF2

# Open the PDF file in read-binary mode
with open("D:\PYTHON\CC_MCT02_27 JUN 24_PRACTICALS.pdf", "rb") as pdf_file:
    # Create a PDF reader object
    reader = PyPDF2.PdfReader(pdf_file)
    
    # Get the number of pages
    num_pages = len(reader.pages)
    print(f"Total Pages: {num_pages}")
    
    # Extract text from each page
    for page_num in range(num_pages):
        page = reader.pages[page_num]
        text = page.extract_text()
        print(f"\n--- Page {page_num + 1} ---\n")
        print(text)

