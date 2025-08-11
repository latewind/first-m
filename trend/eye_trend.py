import akshare as ak
import talib
import numpy as np
import pandas as pd

def is_visual_uptrend(symbol, period=120):
    # 检查symbol格式
    if not (isinstance(symbol, str) and len(symbol) == 6 and symbol.isdigit()):
        print(f"股票代码格式错误: {symbol}")
        return False
    # 获取数据
    df = ak.stock_zh_a_hist(symbol=symbol, period="daily", adjust="", start_date=20250711, end_date=202508011)
    if df is None or df.empty:
        print(f"未获取到数据，可能是股票代码错误或无数据: {symbol}")
        return False
    if len(df) < period:
        print(f"数据长度不足: {symbol} 仅有{len(df)}天")
        return False
    data = df.tail(period)
    closes = data['收盘'].values
    highs = data['最高'].values
    lows = data['最低'].values
    volumes = data['成交量'].values
    
    # 1. 形态检查：高点/低点阶梯上升
    peak_rise = (highs[-3] > highs[-6] > highs[-9]) and (lows[-3] > lows[-6])
    
    # 2. 均线系统：5日线斜率>30°且站上60日线
    ma5 = talib.MA(closes, timeperiod=5)
    ma60 = talib.MA(closes, timeperiod=60)
    ma5_slope = np.arctan((ma5[-1] - ma5[-5]) / 5) * (180/np.pi)  # 角度计算
    ma_condition = (ma5[-1] > ma60[-1]) and (ma5_slope > 30)
    
    # 3. 动量验证：MACD金叉 + RSI中性偏强
    macd, _, _ = talib.MACD(closes)
    rsi = talib.RSI(closes, timeperiod=14)
    momentum_ok = (macd[-1] > macd[-3]) and (50 < rsi[-1] < 70)
    
    # 4. 量能确认：近期放量突破
    vol_ma20 = talib.MA(volumes, timeperiod=20)
    breakout = (closes[-1] > highs[-20:].max()) and (volumes[-1] > vol_ma20[-1] * 1.5)
    
    # 综合判断（满足3个条件即视为肉眼可见上升趋势）
    conditions = [peak_rise, ma_condition, momentum_ok, breakout]
    return sum(conditions) >= 3

# 示例：检测宁德时代是否处于上升趋势
print(is_visual_uptrend('600410',10))  # akshare用6位数字代码