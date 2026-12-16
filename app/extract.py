import pymupdf
def extract_text(path):
    doc = pymupdf.open(path)
    resume_text = ""
    for page in doc:
        resume_text += page.get_text()
    return resume_text
text = extract_text("data/sample_resume.pdf")
print(text)


    