# ==========================================================
# RAG Pipeline
#
# Responsibilities:
# - Read documents from data/documents/
# - Chunk documents
# - Generate embeddings
# - Persist FAISS index into vector_db/
# - Load persisted FAISS
# - Retrieve chunks only
#
# Output:
# retrieved_chunks
#
# No agent logic.
# No synthesis.
# ==========================================================
import os
from dotenv import load_dotenv

load_dotenv()
from langchain_openai import OpenAIEmbeddings
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
import zipfile

embedding_model = OpenAIEmbeddings(
    model="text-embedding-3-small"
)


DOCUMENTS_DIR = "data/documents"

POLICY_DIR = os.path.join(
    DOCUMENTS_DIR,
    "policy_documents"
)

POLICY_DIR = os.path.join(
    DOCUMENTS_DIR,
    "policy_documents",
    "policy_documents"
)

if not os.path.exists(POLICY_DIR):

    with zipfile.ZipFile(
        POLICY_ZIP,
        "r"
    ) as zip_ref:

        zip_ref.extractall(
            POLICY_DIR
        )

VECTOR_DB_DIR = "vector_db"


assert os.path.exists(
    POLICY_DIR
), f"❌ Policy documents not found at {POLICY_DIR}"


all_pages = []

pdf_files = []

for root, _, files in os.walk(
    POLICY_DIR
):

    for file in files:

        if file.endswith(
            ".pdf"
        ):

            pdf_files.append(
                os.path.join(
                    root,
                    file
                )
            )


for pdf_file in pdf_files:

    loader = PyPDFLoader(
        pdf_file
    )
    pages = loader.load()

    all_pages.extend(pages)


text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=300,
    length_function=len,
    separators=[
        "\n\n",
        "\n",
        ". ",
        " ",
        ""
    ]
)


chunks = text_splitter.split_documents(
    all_pages
)


if os.path.exists(
    os.path.join(
        VECTOR_DB_DIR,
        "index.faiss"
    )
):

    policy_vectorstore = (
        FAISS.load_local(
            VECTOR_DB_DIR,
            embedding_model,
            allow_dangerous_deserialization=True
        )
    )

else:

    policy_vectorstore = (
        FAISS.from_documents(
            chunks,
            embedding_model
        )
    )

    policy_vectorstore.save_local(
        VECTOR_DB_DIR
    )

policy_retriever_chain = (
    policy_vectorstore
    .as_retriever(
        search_kwargs={
            "k": 4
        }
    )
)