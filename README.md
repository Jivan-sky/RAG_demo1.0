# 私有化知识库 RAG 智能客服

基于 **LangChain + Chroma** 的服饰售后知识问答 Demo：文档经 MD5 去重后分块入库，检索 Top-K 片段拼接提示词，调用通义千问（DashScope）生成回答；多轮对话按会话落盘持久化，Streamlit 提供对话页与知识库上传入口。

## 功能特性

- **检索增强问答** — Chroma 向量库 + DashScope `text-embedding-v4`，用 LCEL 组装 retriever → prompt → LLM 链
- **文档去重** — 入库前对全文取 MD5 并与历史记录比对，重复内容直接跳过，避免重复向量化
- **分块策略** — `RecursiveCharacterTextSplitter`（chunk 1000 / overlap 100，含中英文标点分隔符），短文不切分
- **多轮会话记忆** — 基于 `RunnableWithMessageHistory` + 自定义 `FileChatMessageHistory`，按 session_id 落盘 JSON
- **流式输出** — Streamlit `write_stream` 边生成边展示
- **知识库热更新** — 网页上传 TXT 即时入库生效，无需重启

## 技术架构

```
用户 → Streamlit 对话页 (app_qa.py)
         ↓
      RagService (rag.py) — LCEL Chain
         ↓
   ┌─────┴──────┐
   │ Retriever  │  Chroma + text-embedding-v4 (Top-K)
   └─────┬──────┘
         ↓
   PromptTemplate（参考资料 + 对话历史 + 用户提问）
         ↓
   ChatTongyi (qwen3-max) → StrOutputParser → 流式返回

知识库侧：TXT 上传 (app_file_uploader.py) → MD5 去重 → 分块 → Chroma 入库
```

## 技术栈

| 组件 | 技术 |
|------|------|
| 框架 | LangChain（LCEL / RunnableWithMessageHistory） |
| 向量库 | Chroma |
| 模型服务 | 阿里云百炼 DashScope |
| 嵌入模型 | text-embedding-v4 |
| 对话模型 | qwen3-max（ChatTongyi） |
| 前端 | Streamlit |

## 目录结构

```
├── app_qa.py                 # 对话主程序（Streamlit）
├── app_file_uploader.py      # 知识库更新程序（Streamlit）
├── rag.py                    # RAG 核心服务：组装检索 + 提示词 + 模型链
├── knowledge_base.py         # 知识库服务：MD5 去重、分块、向量化入库
├── vector_stores.py          # 向量存储服务：返回 Chroma retriever
├── file_history_store.py     # 多轮会话记忆：按 session_id 落盘
├── config_data.py            # 配置：分块参数、模型名、会话配置
├── Specification             # 模块职责说明
├── data/                     # 知识库文本（尺码推荐 / 洗涤养护 / 颜色选择）
├── chroma_db/                # 向量库本地持久化目录（运行时生成）
├── chat_history/             # 会话历史落盘目录（运行时生成）
└── md5/                      # 已入库文档的 MD5 记录
```

## 快速开始

```bash
pip install -r requirements.txt
export DASHSCOPE_API_KEY=sk-xxx     # Windows: set DASHSCOPE_API_KEY=sk-xxx
```

两个进程分别对应知识库更新与对话：

```bash
streamlit run app_file_uploader.py   # 上传 TXT 扩充知识库
streamlit run app_qa.py              # 打开对话页面
```

## 说明

- 样例知识库为服饰售后场景（洗涤养护 / 颜色选择 / 尺码推荐），可直接替换 `data/` 下的文本
- `chroma_db/`、`chat_history/`、`md5/md5.text` 已加入 `.gitignore`，均为可重建的运行时数据
