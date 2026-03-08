#!/usr/bin/env python3
"""
股票行情推送脚本 - 改进版
支持：分钟级推送 + 异常波动检测 + 交易时段控制
"""

import json
import requests
import sys
from datetime import datetime
from pathlib import Path

# 配置
STOCKS = ["002466", "002192"]  # 天齐锂业、融捷股份
STATE_FILE = Path("/root/.openclaw/workspace/scripts/stock_state.json")
THRESHOLD = 1.0  # 异常波动阈值 1%

# 交易时段：9:30-11:30, 13:00-15:00
def is_trading_time():
    now = datetime.now()
    weekday = now.weekday()
    hour = now.hour
    minute = now.minute
    time_val = hour * 100 + minute
    
    # 周末不交易
    if weekday >= 5:
        return False, "周末休市"
    
    # 上午 9:30-11:30
    if 930 <= time_val < 1130:
        return True, "上午交易时段"
    
    # 下午 13:00-15:00
    if 1300 <= time_val < 1500:
        return True, "下午交易时段"
    
    # 午休时间
    if 1130 <= time_val < 1300:
        return False, "午休时间"
    
    # 收盘后
    if time_val >= 1500:
        return False, "已收盘"
    
    # 开盘前
    return False, "未开盘"

def get_stock_data(stock_code):
    """获取股票数据"""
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
        
        return {
            'code': stock_code,
            'name': name,
            'price': current,
            'change_pct': change_pct,
            'yesterday': yesterday
        }
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        return None

def load_state():
    """加载上次价格状态"""
    if STATE_FILE.exists():
        try:
            with open(STATE_FILE, 'r') as f:
                return json.load(f)
        except:
            return {}
    return {}

def save_state(state):
    """保存价格状态"""
    with open(STATE_FILE, 'w') as f:
        json.dump(state, f, indent=2)

def check_alert(stock_data, state):
    """检查是否触发异常波动"""
    code = stock_data['code']
    current_price = stock_data['price']
    current_pct = stock_data['change_pct']
    
    # 检查涨跌幅绝对值
    if abs(current_pct) >= THRESHOLD:
        return True, f"涨跌幅 {current_pct:+.2f}% (≥{THRESHOLD}%)"
    
    # 检查与上次价格的变化
    if code in state:
        last_price = state[code].get('price', current_price)
        if last_price > 0:
            price_change = abs(current_price - last_price) / last_price * 100
            if price_change >= THRESHOLD:
                return True, f"价格变动 {price_change:.2f}% (≥{THRESHOLD}%)"
    
    return False, ""

def format_message(stocks_data, alerts, is_alert=False):
    """格式化消息"""
    now = datetime.now().strftime("%H:%M")
    
    if is_alert:
        lines = [f"🚨 股票异常波动提醒 ({now})"]
        lines.append("=" * 40)
    else:
        lines = [f"📊 股票行情 ({now})"]
        lines.append("-" * 40)
    
    for data in stocks_data:
        emoji = "🔴" if data['change_pct'] > 0 else "🟢" if data['change_pct'] < 0 else "⚪"
        lines.append(f"{emoji} {data['name']} ({data['code']})")
        lines.append(f"   价格: ¥{data['price']:.2f}")
        lines.append(f"   涨跌: {data['change_pct']:+.2f}%")
        
        # 如果是异常波动，添加标记
        if data['code'] in alerts:
            lines.append(f"   ⚠️ {alerts[data['code']]}")
        lines.append("")
    
    return "\n".join(lines)

def main():
    # 检查交易时间
    is_trading, reason = is_trading_time()
    
    if not is_trading:
        print(f"⏸️ 跳过推送 - {reason}")
        return 0
    
    print(f"✅ {reason} - 开始获取行情...")
    
    # 加载状态
    state = load_state()
    
    # 获取股票数据
    stocks_data = []
    alerts = {}
    
    for code in STOCKS:
        data = get_stock_data(code)
        if data:
            stocks_data.append(data)
            
            # 检查异常波动
            is_alert, alert_reason = check_alert(data, state)
            if is_alert:
                alerts[code] = alert_reason
                print(f"🚨 异常: {data['name']} - {alert_reason}")
            
            # 更新状态
            state[code] = {
                'price': data['price'],
                'change_pct': data['change_pct'],
                'time': datetime.now().isoformat()
            }
    
    # 保存状态
    save_state(state)
    
    if not stocks_data:
        print("❌ 未能获取任何股票数据")
        return 1
    
    # 输出结果
    if alerts:
        # 有异常波动，输出提醒格式
        msg = format_message(stocks_data, alerts, is_alert=True)
        print("\n" + "="*50)
        print("ALERT_MODE")
        print("="*50)
        print(msg)
    else:
        # 正常行情
        msg = format_message(stocks_data, alerts, is_alert=False)
        print("\n" + msg)
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
