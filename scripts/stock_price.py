#!/usr/bin/env python3
"""
获取股票实时价格 + 短时波动检测
支持新浪财经数据源
"""
import requests
import json
import sys
import re
import os

# 短时波动阈值（%）- 相邻两次采样的变化
ALERT_THRESHOLD = 1.0

# 状态文件路径
STATE_FILE = "/root/.openclaw/workspace/scripts/stock_state.json"

def load_state():
    """加载上次的价格状态"""
    if os.path.exists(STATE_FILE):
        try:
            with open(STATE_FILE, 'r') as f:
                return json.load(f)
        except:
            return {}
    return {}

def save_state(state):
    """保存价格状态"""
    with open(STATE_FILE, 'w') as f:
        json.dump(state, f)

def get_stock_price_sina(stock_code):
    """
    从新浪财经获取股票实时价格
    stock_code: 6位股票代码
    """
    # 判断是深圳还是上海
    if stock_code.startswith('6'):
        full_code = f"sh{stock_code}"  # 上海
    else:
        full_code = f"sz{stock_code}"  # 深圳

    url = f"https://hq.sinajs.cn/list={full_code}"
    headers = {
        'Referer': 'https://finance.sina.com.cn',
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.0'
    }

    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.encoding = 'gb2312'

        # 解析返回数据
        match = re.search(r'var hq_str_[^=]+="([^"]+)"', response.text)
        if not match:
            return None

        data = match.group(1).split(',')
        if len(data) < 33:
            return None

        # 解析字段
        stock_name = data[0]  # 股票名称
        today_open = float(data[1])      # 今日开盘价
        yesterday_close = float(data[2]) # 昨日收盘价
        current_price = float(data[3])   # 当前价格
        today_high = float(data[4])      # 今日最高价
        today_low = float(data[5])       # 今日最低价

        # 计算涨跌幅
        change = current_price - yesterday_close
        change_percent = (change / yesterday_close) * 100

        return {
            'name': stock_name,
            'code': stock_code,
            'current': current_price,
            'open': today_open,
            'close': yesterday_close,
            'high': today_high,
            'low': today_low,
            'change': change,
            'change_percent': change_percent,
            'time': data[31] + ' ' + data[32]  # 日期 时间
        }
    except Exception as e:
        return {'error': str(e), 'code': stock_code}

def format_stock_info(stock_data, is_alert=False, short_change_percent=None):
    """格式化股票信息输出"""
    if 'error' in stock_data:
        return f"❌ 获取 {stock_data['code']} 失败: {stock_data['error']}"

    name = stock_data['name']
    code = stock_data['code']
    current = stock_data['current']
    change = stock_data['change']
    change_percent = stock_data['change_percent']

    # 涨跌符号
    if change > 0:
        emoji = "📈"
        sign = "+"
    elif change < 0:
        emoji = "📉"
        sign = ""
    else:
        emoji = "➖"
        sign = ""

    # 异常波动标记
    if is_alert and short_change_percent is not None:
        alert_emoji = "🚨【短时波动】"
        short_sign = "+" if short_change_percent > 0 else ""
        short_info = f"\n⚡ 1分钟波动: {short_sign}{short_change_percent:.2f}%"
    else:
        alert_emoji = ""
        short_info = ""

    return f"""{alert_emoji}{emoji} {name}({code})
💰 当前价: {current:.2f}
📊 今日涨跌: {sign}{change:.2f} ({sign}{change_percent:.2f}%){short_info}
⏰ 时间: {stock_data['time']}
---"""

def check_short_term_alert(stock_data, prev_data):
    """
    检查短时波动
    返回: (是否触发, 波动百分比)
    """
    if 'error' in stock_data or not prev_data:
        return False, 0

    current_price = stock_data['current']
    prev_price = prev_data.get('current', current_price)

    if prev_price == 0:
        return False, 0

    # 计算相邻两次的价格变化百分比
    short_change_percent = ((current_price - prev_price) / prev_price) * 100

    if abs(short_change_percent) >= ALERT_THRESHOLD:
        return True, short_change_percent

    return False, short_change_percent

if __name__ == "__main__":
    # 天齐锂业: 002466
    # 融捷股份: 002192
    stocks = ['002466', '002192']

    # 加载上次状态
    state = load_state()
    alerts = []
    regular = []

    for stock_code in stocks:
        data = get_stock_price_sina(stock_code)

        if 'error' not in data:
            prev_data = state.get(stock_code)

            # 检查短时波动
            is_alert, short_change = check_short_term_alert(data, prev_data)

            if is_alert:
                alerts.append(format_stock_info(data, is_alert=True, short_change_percent=short_change))
            else:
                regular.append(format_stock_info(data, is_alert=False))

            # 更新状态
            state[stock_code] = {
                'current': data['current'],
                'change_percent': data['change_percent'],
                'time': data['time']
            }
        else:
            regular.append(format_stock_info(data, is_alert=False))

    # 保存状态
    save_state(state)

    # 输出结果
    output = []

    # 优先显示异常波动
    if alerts:
        output.append("🚨🚨🚨 短时波动提醒 🚨🚨🚨")
        output.append("")
        output.extend(alerts)
        output.append("")

    # 常规行情
    if regular:
        output.append("📊 股票实时行情")
        output.append("=" * 30)
        output.extend(regular)

    print("\n".join(output))
