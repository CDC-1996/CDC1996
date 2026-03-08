#!/usr/bin/env python3
"""
股票行情推送脚本 - QQ消息版
直接输出格式化的QQ消息
"""

import json
import requests
import sys
from datetime import datetime
from pathlib import Path

# 配置
STOCKS = ["002466", "002192"]
STATE_FILE = Path("/root/.openclaw/workspace/scripts/stock_state.json")
THRESHOLD = 1.0

def is_trading_time():
    now = datetime.now()
    weekday = now.weekday()
    hour = now.hour
    minute = now.minute
    time_val = hour * 100 + minute
    
    if weekday >= 5:
        return False, "周末休市"
    
    if 930 <= time_val < 1130:
        return True, "上午"
    
    if 1300 <= time_val < 1500:
        return True, "下午"
    
    if 1130 <= time_val < 1300:
        return False, "午休"
    
    return False, "非交易时间"

def get_stock_data(stock_code):
    if stock_code.startswith('6'):
        full_code = f"sh{stock_code}"
    else:
        full_code = f"sz{stock_code}"
    
    url = f"https://hq.sinajs.cn/list={full_code}"
    headers = {
        'Referer': 'https://finance.sina.com.cn',
        'User-Agent': 'Mozilla/5.0'
    }
    
    try:
        resp = requests.get(url, headers=headers, timeout=10)
        resp.encoding = 'gb2312'
        
        import re
        match = re.search(r'var hq_str_[^=]+="([^"]+)"', resp.text)
        if not match:
            return None
        
        data = match.group(1).split(',')
        if len(data) < 10:
            return None
        
        name = data[0]
        current = float(data[3])
        yesterday = float(data[2])
        change_pct = ((current - yesterday) / yesterday * 100) if yesterday > 0 else 0
        high = float(data[4])
        low = float(data[5])
        volume = int(data[8])
        
        return {
            'code': stock_code,
            'name': name,
            'price': current,
            'change_pct': change_pct,
            'high': high,
            'low': low,
            'volume': volume
        }
    except Exception as e:
        return None

def load_state():
    if STATE_FILE.exists():
        try:
            with open(STATE_FILE, 'r') as f:
                return json.load(f)
        except:
            return {}
    return {}

def save_state(state):
    with open(STATE_FILE, 'w') as f:
        json.dump(state, f, indent=2)

def format_qq_message(stocks_data, period):
    """格式化为QQ消息"""
    now = datetime.now().strftime("%H:%M")
    
    lines = [f"📊 股票行情 ({period} {now})", ""]
    
    for data in stocks_data:
        emoji = "🔴" if data['change_pct'] > 0 else "🟢" if data['change_pct'] < 0 else "⚪"
        change_str = f"+{data['change_pct']:.2f}%" if data['change_pct'] > 0 else f"{data['change_pct']:.2f}%"
        
        lines.append(f"{emoji} {data['name']} ({data['code']})")
        lines.append(f"   💰 ¥{data['price']:.2f} ({change_str})")
        lines.append(f"   📈 高:¥{data['high']:.2f} 低:¥{data['low']:.2f}")
        lines.append(f"   📊 成交:{data['volume']/10000:.0f}万手")
        lines.append("")
    
    return "\n".join(lines)

def main():
    is_trading, period = is_trading_time()
    
    if not is_trading:
        print(f"⏸️ {period}，跳过推送")
        return 0
    
    state = load_state()
    stocks_data = []
    
    for code in STOCKS:
        data = get_stock_data(code)
        if data:
            stocks_data.append(data)
            state[code] = {
                'price': data['price'],
                'change_pct': data['change_pct'],
                'time': datetime.now().isoformat()
            }
    
    save_state(state)
    
    if not stocks_data:
        print("❌ 获取数据失败")
        return 1
    
    # 输出QQ格式消息
    msg = format_qq_message(stocks_data, period)
    print(msg)
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
