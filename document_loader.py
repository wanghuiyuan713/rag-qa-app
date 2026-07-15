import os
os.environ['HF_ENDPOINT'] = 'https://hf-mirror.com'

import fitz  # PyMuPDF
from langchain_text_splitters import RecursiveCharacterTextSplitter
from sentence_transformers import SentenceTransformer
import chromadb
from config import EMBEDDING_MODEL, CHUNK_SIZE, CHUNK_OVERLAP

# 初始化嵌入模型（第一次运行会自动下载）
print("正在加载嵌入模型（第一次会下载，约200MB）...")
embedder = SentenceTransformer(EMBEDDING_MODEL)
print("嵌入模型加载完成！")


def extract_text_from_pdf(pdf_path):
    """读取PDF中的文字"""
    doc = fitz.open(pdf_path)
    text = ""
    for page in doc:
        text += page.get_text()
    doc.close()
    return text


def split_text(text):
    """把长文本切成小段"""
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        separators=["\n\n", "\n", "。", "；", "，", " ", ""]
    )
    chunks = splitter.split_text(text)
    return chunks


def build_vector_store(chunks, collection_name="doc_chunks"):
    """把文本段转成向量，存入 ChromaDB"""
    # 创建 ChromaDB 客户端（持久化到本地）
    client = chromadb.PersistentClient(
        path=os.path.join(os.path.dirname(__file__), "chroma_db")
    )

    # 获取或创建集合
    try:
        collection = client.get_collection(collection_name)
        collection.delete(collection.get()["ids"])
    except:
        collection = client.create_collection(collection_name)

    # 把每段文本转成向量
    print(f"正在生成 {len(chunks)} 个文本段的向量...")
    embeddings = embedder.encode(chunks).tolist()

    # 存入 ChromaDB
    ids = [f"chunk_{i}" for i in range(len(chunks))]
    collection.add(
        embeddings=embeddings,
        documents=chunks,
        ids=ids
    )
    print("向量存储完成！")
    return collection


def process_pdf(pdf_path, collection_name="doc_chunks"):
    """一键处理PDF：读取 -> 切片 -> 向量化 -> 存储"""
    print(f"正在读取: {pdf_path}")
    text = extract_text_from_pdf(pdf_path)
    print(f"读取到 {len(text)} 个字符")

    chunks = split_text(text)
    print(f"已切分为 {len(chunks)} 个文本段")

    collection = build_vector_store(chunks, collection_name)
    return collection, chunks


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        process_pdf(sys.argv[1])
    else:
        print("用法: python document_loader.py <PDF文件路径>")