#!/bin/bash
# 🚀 GitHub Pages一键部署脚本
# 使用方法：bash deploy-to-github.sh

echo "🐢 忍者神龟MTG攻略 GitHub部署脚本"
echo "=================================="

# 检查必要的工具
check_requirements() {
    echo "🔍 检查依赖工具..."
    
    if ! command -v git &> /dev/null; then
        echo "❌ Git未安装，请先安装Git"
        echo "Ubuntu/Debian: sudo apt install git"
        echo "macOS: brew install git"
        echo "Windows: 下载Git for Windows"
        exit 1
    fi
    
    if ! command -v curl &> /dev/null; then
        echo "⚠️  curl未安装，部分功能可能受限"
    fi
    
    echo "✅ 依赖检查通过"
}

# 创建GitHub仓库
create_github_repo() {
    echo ""
    echo "📦 创建GitHub仓库..."
    echo "请确保："
    echo "1. 已有GitHub账号"
    echo "2. 已生成GitHub Personal Access Token"
    echo ""
    
    read -p "请输入GitHub用户名: " GITHUB_USERNAME
    read -p "请输入仓库名称 (默认: tmnt-mtg-guide): " REPO_NAME
    REPO_NAME=${REPO_NAME:-tmnt-mtg-guide}
    
    read -sp "请输入GitHub Personal Access Token (输入时不会显示): " GITHUB_TOKEN
    echo ""
    
    # 创建仓库
    echo "正在创建仓库 $REPO_NAME..."
    CREATE_RESPONSE=$(curl -s -X POST \
        -H "Authorization: token $GITHUB_TOKEN" \
        -H "Accept: application/vnd.github.v3+json" \
        https://api.github.com/user/repos \
        -d "{\"name\":\"$REPO_NAME\",\"description\":\"🐢 TMNT MTG Limited Guide\",\"private\":false}")
    
    if echo "$CREATE_RESPONSE" | grep -q "Bad credentials"; then
        echo "❌ Token无效，请检查"
        exit 1
    fi
    
    if echo "$CREATE_RESPONSE" | grep -q "name already exists"; then
        echo "⚠️  仓库已存在，跳过创建"
    else
        echo "✅ 仓库创建成功: https://github.com/$GITHUB_USERNAME/$REPO_NAME"
    fi
    
    GITHUB_URL="https://github.com/$GITHUB_USERNAME/$REPO_NAME.git"
}

# 准备本地文件
prepare_files() {
    echo ""
    echo "📁 准备本地文件..."
    
    # 创建临时目录
    DEPLOY_DIR="/tmp/tmnt-deploy-$(date +%s)"
    mkdir -p "$DEPLOY_DIR"
    
    # 复制HTML文件
    cp "/root/.openclaw/workspace/tmnt-limited-guide.html" "$DEPLOY_DIR/index.html"
    
    # 创建README
    cat > "$DEPLOY_DIR/README.md" << EOF
# 🐢 忍者神龟万智牌限制赛攻略

在线查看：https://$GITHUB_USERNAME.github.io/$REPO_NAME

## 内容包含
- 十大限制赛炸弹分析
- 色组强度评分
- 轮抽策略指南
- 高清卡图展示

## 部署说明
使用GitHub Pages自动部署。

## 卡图来源
卡图来自Scryfall API，版权属于Wizards of the Coast。

## 更新日志
- $(date '+%Y-%m-%d')：初始版本发布
EOF
    
    # 创建CNAME文件（用于自定义域名）
    cat > "$DEPLOY_DIR/CNAME" << EOF
# 如需自定义域名，在此填写域名
# 例如：mtg-guide.example.com
EOF
    
    # 创建.nojekyll文件（禁用Jekyll）
    touch "$DEPLOY_DIR/.nojekyll"
    
    echo "✅ 文件准备完成"
}

# 初始化Git并推送
git_setup_and_push() {
    echo ""
    echo "🔧 设置Git并推送..."
    
    cd "$DEPLOY_DIR"
    
    # 初始化Git
    git init
    git config user.email "deploy@example.com"
    git config user.name "Deploy Bot"
    
    # 添加文件
    git add .
    git commit -m "Deploy TMNT MTG Guide $(date '+%Y-%m-%d %H:%M:%S')"
    
    # 添加远程仓库
    git branch -M main
    git remote add origin "$GITHUB_URL"
    
    # 推送
    echo "正在推送代码..."
    git push -u origin main --force
    
    if [ $? -eq 0 ]; then
        echo "✅ 代码推送成功"
    else
        echo "❌ 推送失败，请检查网络和权限"
        exit 1
    fi
}

# 启用GitHub Pages
enable_github_pages() {
    echo ""
    echo "🌐 启用GitHub Pages..."
    
    # 启用GitHub Pages
    PAGES_RESPONSE=$(curl -s -X POST \
        -H "Authorization: token $GITHUB_TOKEN" \
        -H "Accept: application/vnd.github.v3+json" \
        https://api.github.com/repos/$GITHUB_USERNAME/$REPO_NAME/pages \
        -d '{"source":{"branch":"main","path":"/"}}')
    
    echo "⏳ GitHub Pages正在部署，通常需要1-2分钟..."
    
    # 等待部署完成
    for i in {1..30}; do
        STATUS_RESPONSE=$(curl -s \
            -H "Accept: application/vnd.github.v3+json" \
            https://api.github.com/repos/$GITHUB_USERNAME/$REPO_NAME/pages)
        
        if echo "$STATUS_RESPONSE" | grep -q '"status":"built"'; then
            echo "✅ GitHub Pages部署成功！"
            break
        fi
        
        echo -n "."
        sleep 2
    done
    
    echo ""
}

# 显示结果
show_result() {
    echo ""
    echo "🎉 部署完成！"
    echo "=================================="
    echo "🔗 访问链接："
    echo "https://$GITHUB_USERNAME.github.io/$REPO_NAME"
    echo ""
    echo "📱 手机/电脑均可访问"
    echo "🔄 自动部署，无需手动更新"
    echo ""
    echo "📋 后续操作："
    echo "1. 测试页面加载：打开上方链接"
    echo "2. 分享给朋友：复制链接发送"
    echo "3. 如需更新：修改index.html后重新运行此脚本"
    echo ""
    echo "🐢 祝你比赛顺利！"
}

# 清理
cleanup() {
    echo ""
    echo "🧹 清理临时文件..."
    rm -rf "$DEPLOY_DIR"
    echo "✅ 清理完成"
}

# 主流程
main() {
    echo "🐢 开始部署忍者神龟MTG攻略..."
    echo ""
    
    check_requirements
    create_github_repo
    prepare_files
    git_setup_and_push
    enable_github_pages
    show_result
    cleanup
}

# 执行主函数
main "$@"