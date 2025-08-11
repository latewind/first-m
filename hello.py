import akshare as ak
import pandas as pd
import matplotlib.pyplot as plt

def say_hello():
    print("Hello, world!")

def plot_stock_return_distribution(stock_code: str, start_date: str, end_date: str):
    """
    输入A股股票代码、起止时间，统计每天的涨跌幅分布并绘制柱状图。
    stock_code: 6位股票代码，如 '000001'
    start_date, end_date: 'YYYYMMDD' 格式
    """
    # 设置matplotlib字体为SimHei以支持中文
    plt.rcParams['font.sans-serif'] = ['SimHei']
    plt.rcParams['axes.unicode_minus'] = False
    # 获取股票历史行情
    df = ak.stock_zh_a_hist(symbol=stock_code, period="daily", start_date=start_date, end_date=end_date, adjust="")
    if df.empty:
        print("未获取到数据，请检查股票代码和日期。")
        return
    # 计算涨跌幅
    df['涨跌幅'] = df['收盘'].pct_change() * 100
    df = df.dropna()
    # 绘制柱状图
    plt.figure(figsize=(10,6))
    plt.hist(df['涨跌幅'], bins=30, edgecolor='black')
    plt.title(f"{stock_code} {start_date}-{end_date} 每日涨跌幅分布")
    plt.xlabel("涨跌幅 (%)")
    plt.ylabel("天数")
    plt.grid(True)
    plt.show()

if __name__ == "__main__":
    say_hello()
    # 示例：统计000001在2023年1月1日至2023年12月31日的涨跌幅分布
    plot_stock_return_distribution("000001", "20230101", "20231231")
    pass
