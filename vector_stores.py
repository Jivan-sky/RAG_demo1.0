"""
功能：
    向量存储服务

核心：
    返回1个向量检索器
"""

# 导包
from langchain_chroma import Chroma  # 向量存储服务
import config_data as config  # 导入项目配置数据

# 定义 向量存储服务类
class VectorStoreService:
    def __init__(self, embedding):
        """
        初始化方法，定义向量存储服务类
        :param embedding:  嵌入模型的传入
        """
        self.embedding = embedding
        self.vector_store = Chroma(
            collection_name=config.collection_name,  # 当前向量存储数据库的库名
            embedding_function=embedding,   # 嵌入模型
            persist_directory=config.persist_directory, # 数据本地存储文件夹
        )

    # 定义方法：返回向量检索器，方便加入chain
    def get_retriever(self):
        # 参：k表示检索返回相似文档的数量
        return self.vector_store.as_retriever(serch_kwargs={"k": config.similarity_threshold})



if __name__ == '__main__':
    from langchain_community.embeddings import DashScopeEmbeddings
    retriever = VectorStoreService(DashScopeEmbeddings(model="text-embedding-v4")).get_retriever()

    res = retriever.invoke("我的体重180斤，尺码推荐")
    print(res)