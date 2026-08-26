
from langchain_community.document_loaders import TextLoader

loader = TextLoader("./text_loader.txt")
document = loader.load()


print(document[0].metadata)