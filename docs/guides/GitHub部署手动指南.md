# 🚀 手动部署到GitHub Pages指南

## 📋 准备工作
1. **GitHub账号**：如果没有，注册 https://github.com
2. **Git客户端**：电脑上安装Git
3. **Personal Access Token**：生成教程见下方

## 🔑 生成GitHub Token
1. 登录GitHub
2. 点击头像 → Settings → Developer settings
3. Personal access tokens → Tokens (classic)
4. Generate new token (classic)
5. 勾选权限：`repo` (全选)、`workflow`
6. 生成并复制Token（只会显示一次！）

## 🖥️ 手动部署步骤

### **第一步：创建GitHub仓库**
1. 访问 https://github.com/new
2. 填写：
   - Repository name: `tmnt-mtg-guide` (或其他名称)
   - Description: `🐢 TMNT MTG Limited Guide`
   - Public (公开)
   - 不要勾选"Initialize with README"
3. 点击Create repository

### **第二步：下载并准备文件**
1. 下载HTML文件：[tmnt-limited-guide.html](文件在本地路径)
2. 重命名为 `index.html`
3. 创建 `README.md` 文件（可选）

### **第三步：上传到GitHub**
**方法A：使用Git命令行**
```bash
# 1. 克隆仓库
git clone https://github.com/你的用户名/tmnt-mtg-guide.git
cd tmnt-mtg-guide

# 2. 复制文件
cp /path/to/tmnt-limited-guide.html index.html

# 3. 添加并提交
git add index.html
git commit -m "Deploy TMNT MTG Guide"

# 4. 推送
git push origin main
```

**方法B：使用GitHub网页上传**
1. 进入刚创建的仓库
2. 点击"Add file" → "Upload files"
3. 拖拽 `index.html` 文件
4. 填写提交信息
5. 点击"Commit changes"

### **第四步：启用GitHub Pages**
1. 进入仓库 → Settings → Pages
2. Branch: 选择 `main` 分支
3. Folder: 选择 `/ (root)`
4. 点击Save

### **第五步：等待部署**
1. 等待1-2分钟
2. 刷新页面查看状态
3. 当显示"Your site is published at..."时完成

## 🌐 访问链接
部署完成后，访问：
```
https://你的用户名.github.io/tmnt-mtg-guide
```

## 📱 测试
1. 在电脑浏览器打开链接
2. 在手机浏览器打开链接
3. 检查图片加载、布局显示

## 🔧 故障排除

### **图片不显示**
原因：Scryfall API可能被墙
解决：
1. 使用代理访问
2. 或替换为本地图片

### **页面404错误**
原因：GitHub Pages未正确设置
解决：
1. 检查仓库设置中的Pages配置
2. 确认文件名为 `index.html`

### **样式错乱**
原因：CSS加载问题
解决：
1. 清除浏览器缓存
2. 检查控制台错误

## 🔄 更新内容
如需更新攻略：
1. 修改 `index.html` 文件
2. 重新上传到GitHub
3. GitHub Pages会自动更新

## 📞 获取帮助
- GitHub文档：https://docs.github.com/pages
- 万智牌社区求助
- 或联系我协助

---

## ✅ 部署检查清单
- [ ] GitHub账号已注册
- [ ] Personal Access Token已生成
- [ ] 仓库已创建
- [ ] HTML文件已重命名为index.html
- [ ] 文件已上传
- [ ] GitHub Pages已启用
- [ ] 页面能正常访问
- [ ] 手机端测试通过

**祝你部署顺利！** 🎮