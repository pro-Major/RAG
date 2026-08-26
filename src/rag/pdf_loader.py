
from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader("./pdf_test.pdf")
documents = loader.load()


print(documents)

