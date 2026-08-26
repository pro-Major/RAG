from langchain_community.document_loaders import WebBaseLoader

loader = WebBaseLoader("https://wiffy.ai/")

documents = loader.load()

print(documents[0].page_content)
