from typing import Callable, List
import akshare as ak

class StockFilter:
    def __init__(self, func: Callable[[str], bool]):
        self.func = func

    def __call__(self, stock_code: str) -> bool:
        return self.func(stock_code)

    def __and__(self, other):
        return StockFilter(lambda code: self(code) and other(code))

    def __or__(self, other):
        return StockFilter(lambda code: self(code) or other(code))

    def __invert__(self):
        return StockFilter(lambda code: not self(code))

# 示例：定义具体的过滤器
def price_above(threshold: float) -> StockFilter:
    def f(stock_code: str):
        # ...实际应获取股票价格，这里仅为示例...
        return True  # 替换为实际逻辑
    return StockFilter(f)

def volume_above(threshold: float) -> StockFilter:
    def f(stock_code: str):
        # ...实际应获取成交量，这里仅为示例...
        return True  # 替换为实际逻辑
    return StockFilter(f)

def recent_up_trend(days: int = 5, min_increase: float = 2.0) -> StockFilter:
    """
    过滤近期走势为上升的股票。
    days: 判断上升趋势的天数窗口
    min_increase: 最低涨幅百分比
    """
    def f(stock_code: str):
        try:
            df = ak.stock_zh_a_hist(symbol=stock_code, period="daily", adjust="", start_date=None, end_date=None)
            if df.empty or len(df) < days:
                return False
            recent = df.tail(days)
            close_prices = recent['收盘'].values
            # 判断整体趋势为上升：最后一天收盘价高于第一天，且涨幅超过阈值
            pct_increase = (close_prices[-1] - close_prices[0]) / close_prices[0] * 100
            return close_prices[-1] > close_prices[0] and pct_increase >= min_increase
        except Exception:
            return False
    return StockFilter(f)

# 组合用法示例
# filter1 = price_above(10) & volume_above(1000000)
# result = [code for code in stock_list if filter1(code)]
# result = [code for code in stock_list if filter1(code)]
