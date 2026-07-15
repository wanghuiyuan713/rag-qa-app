"""
检索 + 问答：根据问题找相关文档段，然后让DeepSeek回答
"""
import os
from openai import OpenAI
from sentence_transformers import SentenceTransformer
import chromadb
from config import (
    DEEPSEEK_API_KEY, DEEPSEEK_BASE_URL, DEEPSEEK_MODEL,
    EMBEDDING_MODEL
)

# 初始化
client = OpenAI(api_key=DEEPSEEK_API_KEY, base_url=DEEPSEEK_BASE_URL)
embedder = SentenceTransformer(EMBEDDING_MODEL)
chroma_client = chromadb.PersistentClient(
    path=os.path.join(os.path.dirname(__file__), "chroma_db")
)


def search_docs(query, collection_name="doc_chunks", top_k=5):
    """根据问题搜索最相关的文档段"""
    try:
        collection = chroma_client.get_collection(collection_name)
    except Exception as e:
        return [], f"向量库未找到，请先处理文档。错误: {e}"

    query_embedding = embedder.encode([query]).tolist()
    results = collection.query(
        query_embeddings=query_embedding,
        n_results=top_k
    )
    return results["documents"][0], None


def ask_question(query, collection_name="doc_chunks"):
    """完整流程：搜索 -> 组装 Prompt -> 调用 DeepSeek -> 返回"""
    relevant_docs, error = search_docs(query, collection_name)
    if error:
        return error
    if not relevant_docs:
        return "没有找到相关的文档内容。"

    context = "\n---\n".join(relevant_docs)

    system_prompt = """你是文档问答助手。请根据提供的文档内容回答用户问题。
如果文档内容无法回答问题，请直接说文档中没有相关信息。
请基于文档内容回答，不要编造信息。"""

    user_prompt = f"""以下是文档中的相关内容：

{context}

问题：{query}

请根据上述文档内容回答。"""

    response = client.chat.completions.create(
        model=DEEPSEEK_MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        temperature=0.3,
        timeout=30
    )
    return response.choices[0].message.content

