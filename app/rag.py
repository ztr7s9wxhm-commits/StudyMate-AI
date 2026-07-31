"""RAGコンポーネント: docs/ 配下のノートをベクトル化し、類似検索を行う"""
from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

from app.config import DOCS_DIR, VECTORSTORE_DIR, EMBEDDING_MODEL

_embeddings = None


def get_embeddings():
    global _embeddings
    if _embeddings is None:
        _embeddings = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)
    return _embeddings


def build_vectorstore() -> FAISS:
    """docs/ 配下の .md / .txt を読み込み、チャンク分割してFAISSインデックスを作成する"""
    loader = DirectoryLoader(
        str(DOCS_DIR),
        glob="**/*.*",
        loader_cls=TextLoader,
        loader_kwargs={"encoding": "utf-8"},
    )
    documents = loader.load()

    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=80)
    chunks = splitter.split_documents(documents)

    vectorstore = FAISS.from_documents(chunks, get_embeddings())
    vectorstore.save_local(str(VECTORSTORE_DIR))
    return vectorstore


def load_or_build_vectorstore() -> FAISS:
    if VECTORSTORE_DIR.exists():
        return FAISS.load_local(
            str(VECTORSTORE_DIR), get_embeddings(), allow_dangerous_deserialization=True
        )
    return build_vectorstore()


def get_retriever(k: int = 4):
    vectorstore = load_or_build_vectorstore()
    return vectorstore.as_retriever(search_kwargs={"k": k})
