import fitz

def extraction(file):
    doc=fitz.open(file)
    full_text=""
    for page_num,page in enumerate(doc):
        print(f"page : {page_num +1} ")
        full_text+=page.get_text()
        print(f"{full_text}")
    doc.close()
    return full_text



extraction("C:\\Users\\Ayoub\\Downloads\\Enoncé_G2.pdf")