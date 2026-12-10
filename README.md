# 智能文档问答系统（RAG）

## 一、项目介绍

基于 RAG（检索增强生成）技术开发的 PDF 文档问答系统。用户上传 PDF 后，系统提取文本、切片、向量化并存储，通过语义检索找到相关内容，再调用大语言模型生成回答。

## 二、技术栈

- Python
- Streamlit
- LangChain Text Splitters
- Sentence Transformers
- ChromaDB
- DeepSeek API
- PyMuPDF

## 三、核心功能

1. PDF 文档上传与文本提取。
2. 使用 RecursiveCharacterTextSplitter 进行文本切片。
3. 使用 Sentence Transformers 生成文本向量。
4. 使用 ChromaDB 实现向量持久化存储。
5. 根据用户问题检索相关文档片段。
6. 调用 DeepSeek API 生成基于文档内容的回答。

## 四、项目运行

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 配置环境变量

复制 `.env.example` 并重命名为 `.env`，填写自己的 DeepSeek API Key：

```env
DEEPSEEK_API_KEY=你的API_KEY
DEEPSEEK_BASE_URL=https://api.deepseek.com
DEEPSEEK_MODEL=deepseek-chat
EMBEDDING_MODEL=BAAI/bge-small-zh-v1.5
```

### 3. 启动项目

```bash
streamlit run app.py
```

## 五、项目结构

```text
rag-qa-app/
├── app.py
├── document_loader.py
├── qa_engine.py
├── config.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## 六、注意事项

- 首次运行需要下载文本向量模型。
- AI 问答功能需要有效的 DeepSeek API Key。
- 向量数据库保存在本地 `chroma_db/` 目录。
- 当前版本主要支持单份 PDF 文档问答。
- 请勿将真实 API Key 或个人隐私文件上传到公开仓库。
