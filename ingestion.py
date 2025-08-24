import os
from dotenv import load_dotenv
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import CharacterTextSplitter

from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_ollama import OllamaEmbeddings
from langchain_pinecone import PineconeVectorStore
from pincone_service import create_pinecone_index

load_dotenv()
if __name__ == "__main__":
    loader = TextLoader(
        "/Users/roshanjoshi/Desktop/langchain-projects/intro_to_vector_dbs/mediumblog1.txt"
    )
    document = loader.load()

    print("splitting..")

    text_splitter = CharacterTextSplitter(chunk_size=1000, chunk_overlap=0)
    texts = text_splitter.split_documents(document)
    print(f"created {len(texts)} chunks")

    googleApiKey = os.environ["GOOGLE_API_KEY"]
    # embeddings = OllamaEmbeddings(model="llama3")
    embeddings = GoogleGenerativeAIEmbeddings(
        model="models/gemini-embedding-001",
        google_api_key=googleApiKey,
    )

    create_pinecone_index()
    print("Ingesting..")
    PineconeVectorStore.from_documents(
        texts, embeddings, index_name=os.environ["INDEX_NAME"]
    )
    print("finish")
