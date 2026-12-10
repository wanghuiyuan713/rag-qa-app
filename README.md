# 智能文档问答系统（RAG）

## 1. 项目介绍

本项目基于 RAG（检索增强生成）技术，实现 PDF 文档上传、文本提取、文本切片、向量化存储、语义检索和 AI 问答。

用户上传 PDF 文档后，可以围绕文档内容提问，系统检索相关文本片段，并调用大语言模型生成回答。

## 2. 技术栈

- Python
- Streamlit
- LangChain Text Splitters
- Sentence Transformers
- ChromaDB
- DeepSeek API
- PyMuPDF

## 3. 核心功能

1. PDF 文档上传与文本提取。
2. 使用文本切分器将长文档拆分为多个文本片段。
3. 使用 Sentence Transformers 将文本转换为向量。
4. 使用 ChromaDB 保存和检索文档向量。
5. 根据用户问题检索相关文本片段。
6. 调用 DeepSeek API，结合检索内容生成回答。

## 4. 项目运行

### 安装依赖

```bash
pip install -r requirements.txt
