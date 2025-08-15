import PyPDF2

#reading pdf file
with open('address.pdf', 'rb') as arquivo_pdf:
    reader_pdf = PyPDF2.PdfReader(arquivo_pdf)

    page_num = len(reader_pdf.pages)
    print(f'total pages: {page_num}')

    pg = 0
    while pg < page_num:
        print(pg)
        page = reader_pdf.pages[pg]
        text = page.extract_text()
        print(f"--- Page Content {pg+1} ---")
        print(text)
        pg += 1



#CRIANDO PDF COM SENHA
user_pass = "123"
owner_pass = "1234"
with open('address.pdf', 'rb') as file2_pdf:
    pdfReader2 = PyPDF2.PdfReader(file2_pdf)

    reader_pdf = PyPDF2.PdfWriter()

    for pagina in pdfReader2.pages:
        reader_pdf.add_page(pagina)    

    reader_pdf.encrypt(user_password=user_pass, owner_password=owner_pass)

    with open("addressWithPassword.pdf", "wb") as exit_file:
        reader_pdf.write(exit_file)




with open('addressWithPassword.pdf', 'rb') as fileWithPass:
    pdfReader = PyPDF2.PdfReader(fileWithPass)
    print(pdfReader.is_encrypted)


    if pdfReader.is_encrypted:
        try:
            pdfReader.decrypt("1235")
            for page in pdfReader.pages:
                print(page.extract_text())
        except:
            print("--Incorrect Password--")

