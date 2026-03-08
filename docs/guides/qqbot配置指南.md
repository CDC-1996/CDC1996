# OpenClaw QQ机器人配置指南

## 🚀 快速开始

### **步骤1：获取QQ机器人凭证**

**官方QQ机器人平台：**
1. 访问 https://q.qq.com/
2. 使用QQ号登录
3. 点击"创建应用" → 选择"机器人"
4. 记录以下信息：
   - **appId**: 应用ID
   - **clientSecret**: 应用密钥  
   - **token**: 机器人令牌

### **步骤2：配置OpenClaw**

**方式A：编辑config.yaml（推荐）**

```yaml
# 在plugins部分添加：
plugins:
  qqbot:
    enabled: true
    appId: "你的APP_ID"
    clientSecret: "你的CLIENT_SECRET"
    token: "你的机器人TOKEN"
    
    # 可选：消息格式设置
    messageFormat:
      useMarkdown: true
      autoConvertTables: false
    
    # 可选：功能设置
    capabilities:
      inlineButtons: "allowlist"  # 或 "all"、"dm"、"group"、"none"
      polls: true
      reactions: true
    
    # 可选：日志级别
    logLevel: "info"
```

**方式B：使用命令行配置**
```bash
# 临时测试配置
export QQ_APP_ID="你的APP_ID"
export QQ_CLIENT_SECRET="你的CLIENT_SECRET" 
export QQ_TOKEN="你的机器人TOKEN"

# 然后启动OpenClaw
openclaw gateway start
```

### **步骤3：启动并测试**

**启动OpenClaw：**
```bash
openclaw gateway restart
```

**查看状态：**
```bash
openclaw status
# 应该能看到qqbot插件已启用
```

**测试连接：**
1. 在QQ上搜索你的机器人名字
2. 添加为好友
3. 发送消息测试

---

## ⚙️ 详细配置选项

### **基础配置参数**

| 参数 | 说明 | 必需 | 示例 |
|------|------|------|------|
| appId | 应用ID | ✅ | "123456789" |
| clientSecret | 应用密钥 | ✅ | "abcdefg123456" |
| token | 机器人令牌 | ✅ | "QQBotToken123" |
| enabled | 是否启用 | ❌ | true |
| intents | 订阅事件 | ❌ | 默认全开 |

### **消息格式设置**
```yaml
messageFormat:
  useMarkdown: true        # 启用Markdown渲染
  autoConvertTables: false # 自动转换表格为文本
  maxMessageLength: 2000   # 消息最大长度
  splitLongMessages: true  # 自动分割长消息
```

### **功能控制**
```yaml
capabilities:
  inlineButtons: "allowlist"  # 内联按钮：all/dem/group/allowlist/none
  polls: true                 # 支持投票
  reactions: true             # 支持表情反应
  voiceMessages: false        # 语音消息（需要额外配置）
```

### **权限控制**
```yaml
# 限制机器人可用范围
allowlist:
  users: ["用户QQ号1", "用户QQ号2"]
  groups: ["群号1", "群号2"]
  
# 或黑名单
blocklist:
  users: []
  groups: []
```

### **日志和调试**
```yaml
logLevel: "info"  # debug/info/warn/error
logRequests: false
logResponses: false
```

---

## 🔧 常见问题解决

### **1. 连接失败**
```
错误：无法连接到QQ服务器
```
**解决方法：**
- 检查APP_ID、CLIENT_SECRET、TOKEN是否正确
- 确认QQ机器人平台已审核通过
- 检查网络连接，可能需要科学上网

### **2. 收不到消息**
```
机器人上线但收不到消息
```
**解决方法：**
- 检查`intents`配置，确保订阅了消息事件
- 在QQ机器人平台检查权限设置
- 查看OpenClaw日志：`openclaw logs`

### **3. 消息发送失败**
```
发送消息时出错
```
**解决方法：**
- 检查消息长度（QQ限制2000字符）
- 检查敏感词过滤
- 查看返回的具体错误信息

### **4. Markdown渲染问题**
```
Markdown格式显示异常
```
**解决方法：**
- 设置`useMarkdown: false`测试
- 检查特殊字符转义
- 简化消息格式

---

## 💬 功能使用示例

### **发送消息**
```bash
# 使用openclaw命令行发送
openclaw message send --channel qqbot --to "用户QQ号" --message "你好！"
```

### **设置定时提醒**
```bash
openclaw cron add \
  --name "提醒喝水" \
  --at "5m" \
  --session isolated \
  --message "💧 该喝水啦！" \
  --deliver \
  --channel qqbot \
  --to "用户QQ号" \
  --delete-after-run
```

### **发送图片**
在消息中使用：
```
<qqimg>https://example.com/image.png</qqimg>
<qqimg>/path/to/local/image.jpg</qqimg>
```

---

## 📊 监控和维护

### **查看连接状态**
```bash
openclaw status
openclaw gateway status
```

### **查看日志**
```bash
# 实时日志
openclaw logs --follow

# 查看特定插件的日志
openclaw logs --filter qqbot

# 错误日志
openclaw logs --level error
```

### **重启服务**
```bash
# 重启网关
openclaw gateway restart

# 重载配置（不重启）
openclaw gateway reload
```

---

## 🚀 高级功能

### **自定义命令**
在配置中添加：
```yaml
commands:
  - trigger: "/天气"
    response: "查询天气中..."
    action: "weather"  # 调用天气技能
    
  - trigger: "/提醒"
    response: "设置提醒"
    action: "cron"  # 调用定时任务
```

### **群组管理**
```yaml
groupManagement:
  autoJoin: false  # 自动同意加群
  welcomeMessage: "欢迎新人！"
  rules: "请遵守群规..."
```

### **数据持久化**
```yaml
storage:
  type: "file"  # 或 database
  path: "./data/qqbot"
  backup: true
```

---

## 🔐 安全建议

### **1. 凭证安全**
- 不要将配置文件上传到公开仓库
- 使用环境变量存储敏感信息
- 定期更新TOKEN

### **2. 权限控制**
- 使用allowlist限制可交互用户
- 关闭不必要的功能
- 监控异常消息

### **3. 备份配置**
```bash
# 备份配置文件
cp ~/.openclaw/config.yaml ~/.openclaw/config.yaml.backup

# 导出当前配置
openclaw config get > config_backup.yaml
```

---

## 📞 技术支持

### **官方文档**
- OpenClaw文档：https://docs.openclaw.ai
- QQ机器人开发文档：https://q.qq.com/wiki/

### **常见错误代码**
| 错误码 | 说明 | 解决方法 |
|--------|------|----------|
| 10001 | 参数错误 | 检查配置格式 |
| 10002 | 权限不足 | 检查机器人权限 |
| 10003 | 频率限制 | 降低请求频率 |
| 10004 | 服务端错误 | 稍后重试 |

### **获取帮助**
1. 查看日志：`openclaw logs --level debug`
2. 社区支持：https://discord.com/invite/clawd
3. GitHub Issues：https://github.com/openclaw/openclaw/issues

---

## ✅ 配置检查清单

- [ ] QQ机器人平台已注册并审核通过
- [ ] 获取了APP_ID、CLIENT_SECRET、TOKEN
- [ ] OpenClaw已更新到最新版本
- [ ] 配置文件格式正确
- [ ] 网络连接正常（可能需要代理）
- [ ] 测试发送和接收消息
- [ ] 设置必要的安全限制

---

**祝配置顺利！如有问题，随时查阅文档或寻求社区帮助。** 🎉

> 提示：首次配置建议先在测试环境进行，确保一切正常后再部署到生产环境。