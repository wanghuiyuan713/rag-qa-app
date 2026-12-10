
import os
import tempfile
import streamlit as st

from document_loader import process_pdf
from qa_engine import ask_question

st.set_page_config(page_title="智能文档问答助手", layout="wide")

st.title("智能文档问答助手")
st.markdown("上传一份 PDF 文档，然后问我关于文档的问题！")

uploaded_file = st.file_uploader("选择一份 PDF 文档", type=["pdf"])

if uploaded_file is not None:
    st.success(f"已上传：{uploaded_file.name}")

    if st.button("处理文档", type="primary"):
        tmp_path = None
        try:
            with tempfile.NamedTemporaryFile(
                delete=False, suffix=".pdf"
            ) as tmp:
                tmp.write(uploaded_file.getvalue())
                tmp_path = tmp.name

            with st.spinner("正在读取、切片、向量化……请稍候"):
                collection, chunks = process_pdf(tmp_path)

            if not chunks:
                st.warning("没有提取到有效文本，请检查 PDF 是否包含可读取的文字。")
                st.session_state.pop("collection_name", None)
            else:
                st.session_state["collection_name"] = "doc_chunks"
                st.session_state["chunks_count"] = len(chunks)
                st.success(f"文档处理完成！共切分为 {len(chunks)} 个文本段。")

        except Exception as e:
            st.error(f"文档处理失败：{e}")

        finally:
            if tmp_path and os.path.exists(tmp_path):
                os.unlink(tmp_path)

if "collection_name" in st.session_state:
    st.divider()
    st.subheader("提问")
    st.caption(f"当前文档已处理，共 {st.session_state['chunks_count']} 个文本段。")

    query = st.text_input(
        "请输入你的问题：",
        placeholder="例如：这份文档主要讲了什么？"
    )

    if query:
        with st.spinner("正在检索并生成答案……"):
            try:
                answer = ask_question(
                    query,
                    st.session_state["collection_name"]
                )
                st.markdown("### 回答")
                st.write(answer)
            except Exception as e:
                st.error(f"问答失败：{e}")
else:
    st.info("先上传并处理一份文档，然后就可以提问了。")

with st.sidebar:
    st.markdown("""
    ### 使用说明
    1. 上传 PDF 文档
    2. 点击处理文档
    3. 输入问题
    4. 获取答案

    ### 注意事项
    - 仅支持 PDF 格式
    - 文档越大处理时间越长
    - 首次使用会自动下载向量模型
    - 中文效果较好
    """)
