#!/usr/bin/env python3
"""
检测股票异常波动，输出触发信息供 cron 任务使用
"""
import requests
import json
import os
import re

ALERT_THRESHOLD = 1.0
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

        return {
            'name': stock_name,
            'code': stock_code,
            'current': current_price,
            'change_percent': change_percent,
            'time': data[31] + ' ' + data[32]
        }
    except Exception as e:
        return {'error': str(e), 'code': stock_code}

def check_alert(stock_data, prev_data):
    if 'error' in stock_data or not prev_data:
        return False, 0

    current_price = stock_data['current']
    prev_price = prev_data.get('current', current_price)

    if prev_price == 0:
        return False, 0

    short_change = ((current_price - prev_price) / prev_price) * 100

    if abs(short_change) >= ALERT_THRESHOLD:
        return True, short_change

    return False, short_change

if __name__ == "__main__":
    stocks = ['002466', '002192']
    state = load_state()
    alerts = []

    for stock_code in stocks:
        data = get_stock_price_sina(stock_code)

        if 'error' not in data:
            prev_data = state.get(stock_code)
            is_alert, short_change = check_alert(data, prev_data)

            if is_alert:
                emoji = "📈" if short_change > 0 else "📉"
                sign = "+" if short_change > 0 else ""
                alerts.append(f"🚨 {emoji} {data['name']}({data['code']}) 短时波动 {sign}{short_change:.2f}%\n💰 当前价: {data['current']:.2f} (今日 {data['change_percent']:+.2f}%)\n⏰ {data['time']}")

            state[stock_code] = {
                'current': data['current'],
                'change_percent': data['change_percent'],
                'time': data['time']
            }

    save_state(state)

    if alerts:
        print("ALERT")
        print("---")
        for alert in alerts:
            print(alert)
            print()
    else:
        print("NO_ALERT")
