#!/usr/bin/env python3
"""
获取股票实时价格并直接输出格式化的推送消息
用于 cron 任务的 deliver 模式
"""
import requests
import json
import os
import re

STATE_FILE = "/root/.openclaw/workspace/scripts/stock_state.json"

def load_state():
    if os.path.exists(STATE_FILE):
        try:
            with open(STATE_FILE, 'r') as f:
                return json.load(f)
        except:
            return {}
    return {}

def save_state(state):
    with open(STATE_FILE, 'w') as f:
        json.dump(state, f)

def get_stock_price_sina(stock_code):
    if stock_code.startswith('6'):
        full_code = f"sh{stock_code}"
    else:
        full_code = f"sz{stock_code}"

    url = f"https://hq.sinajs.cn/list={full_code}"
    headers = {
        'Referer': 'https://finance.sina.com.cn',
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.0'
    }

    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.encoding = 'gb2312'

        match = re.search(r'var hq_str_[^=]+="([^"]+)"', response.text)
        if not match:
            return None

        data = match.group(1).split(',')
        if len(data) < 33:
            return None

        stock_name = data[0]
        current_price = float(data[3])
        yesterday_close = float(data[2])
        change_percent = ((current_price - yesterday_close) / yesterday_close) * 100
        change = current_price - yesterday_close

        return {
            'name': stock_name,
            'code': stock_code,
            'current': current_price,
            'change': change,
            'change_percent': change_percent,
            'time': data[31] + ' ' + data[32]
        }
    except Exception as e:
        return {'error': str(e), 'code': stock_code}

def format_stock_line(data):
    if 'error' in data:
        return f"❌ {data['code']}: 获取失败"

    emoji = "📈" if data['change'] > 0 else "📉" if data['change'] < 0 else "➖"
    sign = "+" if data['change'] > 0 else ""

    return f"{emoji} {data['name']}({data['code']}): {data['current']:.2f} ({sign}{data['change_percent']:.2f}%)"

if __name__ == "__main__":
    stocks = ['002466', '002192']

    lines = []
    lines.append("📊 股票实时行情")
    lines.append("=" * 30)

    for stock_code in stocks:
        data = get_stock_price_sina(stock_code)
        lines.append(format_stock_line(data))

    lines.append(f"⏰ {data.get('time', '') if data else ''}")

    # 输出纯文本格式，用于消息推送
    print("\n".join(lines))
