"""
存放配置数据文件:
    配置文件  (可附加，不可更改)
"""
# 数据文件路径，用户传入的文件存放入该文件夹内
md5_path = "md5/md5.text"

# Chroma
# 数据库的表名
collection_name = "rag"
# 数据本地存储文件夹
persist_directory = "./chroma_db"


# spliter
# 分割后的文本段最大长度
chunk_size = 1000

# 连续文本段之间的字符重叠数量
chunk_overlap = 100

# 自然段落划分的符号
separators = ["\n\n", "\n", ".", "!", "?", "。", "！", "？", " ", ""]

# 设置文本分割的阈值
max_split_char_number = 1000


# 相似的检索阈值
similarity_threshold = 2      # 检索返回相似文档的数量

embedding_model_name = "text-embedding-v4"
chat_model_name = "qwen3-max"  

# 新增：对话历史配置
session_config = {
    "configurable": {
        "session_id": "default_session"
    }
}


