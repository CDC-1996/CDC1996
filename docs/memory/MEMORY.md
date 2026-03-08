# MEMORY.md - 长期记忆

## 👤 用户信息
- **时区**: Asia/Shanghai (GMT+8)
- **QQ openid**: AD1D97CAABA4AB14B94ABB716B936E56

## 🤖 QQ机器人配置
- **AppID**: 102911461
- **Token**: oeNwHRTSJOGyWyHP
- **通道**: qqbot
- **配置文件**: `~/.openclaw/config.yaml`

## 📈 股票监控
- 监控脚本目录: `/root/.openclaw/workspace/scripts/`
- 关注股票: 融捷股份、天齐锂业
- 阈值: 1%涨跌幅
- 相关脚本:
  - `stock_qq_pusher.py` - QQ渠道推送
  - `stock_report_pro.py` - 专业报告生成
  - `stock_alert_trigger.py` - 预警触发

## 🏠 用户关注的房产
- **楼盘**: 中铁诺德壹号望湖轩 / 中铁诺德·观湖轩
- **位置**: 成都天府新区兴隆湖板块
- **均价**: 11269-15378元/m² (2026年2月)

## 💼 用户对象求职
- **专业**: 会计
- **经验**: 银行反洗钱审核
- **目标**: 兴隆湖附近文职/合规/财务岗位

## 🎮 用户兴趣
- 万智牌 (MTG) - 忍者神龟限制赛
- 动漫制作 - 天龙八部同人项目

## 📁 工作区生成文件
### 游戏攻略
- `QQ版忍者神龟攻略.txt` - MTG忍者神龟限制赛简明攻略
- `忍者神龟限制赛图文教程.md` - 完整图文攻略
- `部署指南.md` / `GitHub部署手动指南.md` - 网页部署指南

### 项目文档
- `天龙八部动漫项目.md` - 动漫短片项目策划

### 配置指南
- `QQ机器人快速配置.md` / `qqbot配置指南.md` - QQ Bot配置文档

## ⚠️ 已知问题
- Brave Search API: 未配置
- Tavily API: 未配置
- Chrome扩展: 未连接tab
- API额度可能超限 (429错误)

## 🔧 常用命令
```bash
# QQ定时提醒
openclaw cron add \
  --name "提醒名称" \
  --at "5m" \
  --session isolated \
  --message "消息内容" \
  --deliver \
  --channel qqbot \
  --to "AD1D97CAABA4AB14B94ABB716B936E56" \
  --delete-after-run

# 重启网关
openclaw gateway restart

# 查看状态
openclaw status
```
