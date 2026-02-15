from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from config import EMBED_MODEL, OPENAI_API_KEY


def create_vectorstore(chunks):

    embeddings = OpenAIEmbeddings(
        model=EMBED_MODEL,
        openai_api_key=OPENAI_API_KEY  # ✅ Explicitly passed
    )

    return FAISS.from_documents(chunks, embeddings)

