# 🚀 OpenClaw QQ机器人5分钟快速配置

## 📱 第一步：申请QQ机器人
1. **访问**：https://q.qq.com/
2. **登录**：用你的QQ号
3. **创建应用**：
   - 点击"创建应用" → 选择"机器人"
   - 填写应用名称（随意，如"我的助手"）
4. **记录三个关键信息**：
   - **APP_ID**：应用ID
   - **CLIENT_SECRET**：应用密钥  
   - **TOKEN**：机器人令牌

## ⚙️ 第二步：配置OpenClaw

### **方法A：编辑配置文件**（推荐）
打开配置文件：
```bash
nano ~/.openclaw/config.yaml
```

在文件中**添加或修改**：
```yaml
plugins:
  qqbot:
    enabled: true
    appId: "你的APP_ID"           # 替换成你的
    clientSecret: "你的CLIENT_SECRET" # 替换成你的
    token: "你的TOKEN"             # 替换成你的
```

### **方法B：使用命令行**（快速测试）
```bash
# 临时配置（重启后会失效）
export QQ_APP_ID="你的APP_ID"
export QQ_CLIENT_SECRET="你的CLIENT_SECRET"
export QQ_TOKEN="你的TOKEN"

openclaw gateway restart
```

## 🚀 第三步：启动和测试

### **启动服务**
```bash
openclaw gateway restart
```

### **检查状态**
```bash
openclaw status
# 应该看到 qqbot: ✅ connected
```

### **测试连接**
1. 在QQ搜索你的机器人名字
2. 添加好友
3. 发送"你好"测试

## 💡 基础功能使用

### **发送消息**
```bash
# 给指定用户发消息
openclaw message send --channel qqbot --to "用户QQ号" --message "你好！"

# 定时提醒（5分钟后）
openclaw cron add \
  --name "测试提醒" \
  --at "5m" \
  --message "⏰ 提醒测试！" \
  --deliver \
  --channel qqbot \
  --to "用户QQ号" \
  --delete-after-run
```

### **发送图片**
在消息中使用：
```
<qqimg>https://example.com/image.jpg</qqimg>
```

## 🔧 常见问题

### **1. 连接失败？**
- 检查APP_ID/CLIENT_SECRET/TOKEN是否正确
- 确保QQ机器人已审核通过
- 可能需要科学上网

### **2. 收不到消息？**
- 检查OpenClaw日志：`openclaw logs`
- 确认机器人已添加好友

### **3. 配置不生效？**
- 重启服务：`openclaw gateway restart`
- 检查配置文件格式是否正确

## 📞 获取帮助
1. **查看详细日志**：`openclaw logs --follow`
2. **社区支持**：https://discord.com/invite/clawd  
3. **完整文档**：https://docs.openclaw.ai

---

✅ **完成以上步骤，你的QQ机器人就能正常工作了！**

**高级功能**：如需定时提醒、图片发送、群聊管理等，可查看完整配置文档。

祝配置顺利！有具体问题可截图错误信息再问。🤖