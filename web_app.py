import warnings
warnings.filterwarnings("ignore")

import streamlit as st
import akshare as ak
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="A股涨跌幅分布", layout="centered")

st.title("A股股票每日涨跌幅分布可视化")

stock_code = st.text_input("请输入A股股票代码（6位）", "000001")
start_date = st.text_input("请输入起始日期（YYYYMMDD）", "20230101")
end_date = st.text_input("请输入结束日期（YYYYMMDD）", "20231231")

if st.button("生成分布图"):
    with st.spinner("正在获取数据并生成图表..."):
        try:
            df = ak.stock_zh_a_hist(symbol=stock_code, period="daily", start_date=start_date, end_date=end_date, adjust="")
            if df.empty:
                st.warning("未获取到数据，请检查股票代码和日期。")
            else:
                df['涨跌幅'] = df['收盘'].pct_change() * 100
                df = df.dropna()
                plt.rcParams['font.sans-serif'] = ['SimHei']
                plt.rcParams['axes.unicode_minus'] = False
                fig, ax = plt.subplots(figsize=(10,6))
                ax.hist(df['涨跌幅'], bins=30, edgecolor='black')
                ax.set_title(f"{stock_code} {start_date}-{end_date} 每日涨跌幅分布")
                ax.set_xlabel("涨跌幅 (%)")
                ax.set_ylabel("天数")
                ax.grid(True)
                st.pyplot(fig)
        except Exception as e:
            st.error(f"发生错误: {e}")
