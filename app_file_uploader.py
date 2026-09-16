"""
功能：
    知识库更新主程序( streamlit )

基于Streamlit完成WEB网页 --> 文件上传服务

前置依赖：
    pip install streamlit

Streamlit：
    当WEB页面元素发生变化，则代码重新执行一遍

终端执行指令：
    1.  d:      (因为文件在D盘)
    2.  cd 该项目文件绝对路径
    3.  streamlit run app_file_uploader.py
"""


# 导包
import streamlit as st
from knowledge_base import KnowledgeBaseService
import time

# 添加网页标题
st.title("知识库更新服务")

# 设置文件上传组件
# file_uploader :得到文件上传框
uploader_file = st.file_uploader(
    "请上传TXT文件",
    type=["txt"],
    accept_multiple_files=False,    # False表示进接收一个文件的上传
)


# st.session_state():streamlit自带的一个字典，里面传什么自己决定
# 该字典不会随着页面的刷新而刷新，可以用来保存一些状态信息
# 创建并持久化存储知识库服务实例，确保在 Streamlit 页面刷新时不会重复创建对象。
if "service" not in st.session_state:       # 检查会话状态
    st.session_state["service"] = KnowledgeBaseService()    # 创建服务对象


if uploader_file is not None:
    # 提取文件的信息
    file_name = uploader_file.name
    file_type = uploader_file.type
    file_size = uploader_file.size / 1024   # 文件大小为1024， 得到文件大小KB

    st.subheader(f"文件名：{file_name}")    # 显示文件名(subheader:二级标题)
    st.write(f"格式：{file_type} | 大小：{file_size:.2f} KB")

    # get_value: 获取文件的值 --> bytes -->  decode("utf-8")
    text = uploader_file.getvalue().decode("utf-8")

    with st.spinner("载入知识库中。。。"):  # 在spinner内的代码执行过程中，会有一个转圈动画
        time.sleep(1)        # 模拟处理延迟（实际项目中可删除）
        result = st.session_state["service"].upload_by_str(text, file_name)
        st.write(result)
