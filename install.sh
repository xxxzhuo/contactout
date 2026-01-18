#!/bin/bash

# ContactOut 爬虫项目 Linux/Mac 安装脚本

set -e  # 遇到错误时退出

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# 打印函数
print_success() {
    echo -e "${GREEN}✅ $1${NC}"
}

print_error() {
    echo -e "${RED}❌ $1${NC}"
}

print_warning() {
    echo -e "${YELLOW}⚠️  $1${NC}"
}

print_info() {
    echo -e "$1"
}

# 检查命令是否存在
command_exists() {
    command -v "$1" >/dev/null 2>&1
}

echo "================================================================"
echo "ContactOut 爬虫项目 Linux/Mac 安装脚本"
echo "================================================================"
echo

# 1. 检查Python环境
echo "1. 检查Python环境..."
if command_exists python3; then
    PYTHON_CMD="python3"
    PYTHON_VERSION=$(python3 --version 2>&1 | cut -d' ' -f2)
    print_success "Python3环境检查通过: $PYTHON_VERSION"
elif command_exists python; then
    PYTHON_CMD="python"
    PYTHON_VERSION=$(python --version 2>&1 | cut -d' ' -f2)
    # 检查是否为Python 3
    if [[ $PYTHON_VERSION == 3.* ]]; then
        print_success "Python环境检查通过: $PYTHON_VERSION"
    else
        print_error "需要Python 3.8或更高版本，当前版本: $PYTHON_VERSION"
        exit 1
    fi
else
    print_error "Python未安装"
    echo "请先安装Python 3.8或更高版本"
    echo "Ubuntu/Debian: sudo apt-get install python3 python3-pip"
    echo "CentOS/RHEL: sudo yum install python3 python3-pip"
    echo "macOS: brew install python3"
    exit 1
fi

# 2. 检查pip
echo
echo "2. 检查pip..."
if command_exists pip3; then
    PIP_CMD="pip3"
    print_success "pip3检查通过"
elif command_exists pip; then
    PIP_CMD="pip"
    print_success "pip检查通过"
else
    print_error "pip不可用"
    echo "请安装pip:"
    echo "Ubuntu/Debian: sudo apt-get install python3-pip"
    echo "CentOS/RHEL: sudo yum install python3-pip"
    echo "macOS: python3 -m ensurepip --upgrade"
    exit 1
fi

# 3. 升级pip
echo
echo "3. 升级pip..."
if $PYTHON_CMD -m pip install --upgrade pip; then
    print_success "pip升级完成"
else
    print_warning "pip升级失败，但继续安装"
fi

# 4. 安装依赖包
echo
echo "4. 安装Python依赖包..."
if [ -f "requirements.txt" ]; then
    if $PYTHON_CMD -m pip install -r requirements.txt; then
        print_success "依赖包安装完成"
    else
        print_error "依赖包安装失败"
        exit 1
    fi
else
    print_error "requirements.txt文件不存在"
    exit 1
fi

# 5. 检查Chrome和ChromeDriver
echo
echo "5. 检查Chrome和ChromeDriver..."

# 检查Chrome浏览器
if command_exists google-chrome; then
    CHROME_VERSION=$(google-chrome --version 2>/dev/null | cut -d' ' -f3)
    print_success "Chrome浏览器已安装: $CHROME_VERSION"
elif command_exists chromium-browser; then
    CHROME_VERSION=$(chromium-browser --version 2>/dev/null | cut -d' ' -f2)
    print_success "Chromium浏览器已安装: $CHROME_VERSION"
elif [[ "$OSTYPE" == "darwin"* ]] && [ -d "/Applications/Google Chrome.app" ]; then
    print_success "Chrome浏览器已安装 (macOS)"
else
    print_warning "Chrome浏览器未找到"
    echo "请安装Chrome浏览器:"
    echo "Ubuntu/Debian: wget -q -O - https://dl.google.com/linux/linux_signing_key.pub | sudo apt-key add -"
    echo "               sudo sh -c 'echo \"deb [arch=amd64] http://dl.google.com/linux/chrome/deb/ stable main\" >> /etc/apt/sources.list.d/google-chrome.list'"
    echo "               sudo apt-get update && sudo apt-get install google-chrome-stable"
    echo "CentOS/RHEL: sudo yum install https://dl.google.com/linux/direct/google-chrome-stable_current_x86_64.rpm"
    echo "macOS: brew install --cask google-chrome"
fi

# 检查ChromeDriver
if command_exists chromedriver; then
    CHROMEDRIVER_VERSION=$(chromedriver --version 2>/dev/null | cut -d' ' -f2)
    print_success "ChromeDriver在系统PATH中找到: $CHROMEDRIVER_VERSION"
elif [ -f "chromedriver" ] || [ -f "chromedriver.exe" ]; then
    print_success "ChromeDriver在项目目录中找到"
else
    print_warning "ChromeDriver未找到"
    echo "请下载ChromeDriver并:"
    echo "1. 将其放在项目根目录中，或"
    echo "2. 将其添加到系统PATH中"
    echo "下载地址: https://chromedriver.chromium.org/"
    echo
    echo "自动安装ChromeDriver (需要sudo权限):"
    read -p "是否自动安装ChromeDriver? (y/n): " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        echo "正在安装ChromeDriver..."
        if [[ "$OSTYPE" == "linux-gnu"* ]]; then
            # Linux
            CHROME_VERSION=$(google-chrome --version 2>/dev/null | cut -d' ' -f3 | cut -d'.' -f1)
            CHROMEDRIVER_URL="https://chromedriver.storage.googleapis.com/LATEST_RELEASE_${CHROME_VERSION}"
            LATEST_VERSION=$(curl -s $CHROMEDRIVER_URL)
            wget -O /tmp/chromedriver.zip "https://chromedriver.storage.googleapis.com/${LATEST_VERSION}/chromedriver_linux64.zip"
            unzip /tmp/chromedriver.zip -d /tmp/
            sudo mv /tmp/chromedriver /usr/local/bin/
            sudo chmod +x /usr/local/bin/chromedriver
            rm /tmp/chromedriver.zip
            print_success "ChromeDriver安装完成"
        elif [[ "$OSTYPE" == "darwin"* ]]; then
            # macOS
            if command_exists brew; then
                brew install chromedriver
                print_success "ChromeDriver安装完成"
            else
                print_warning "请先安装Homebrew或手动安装ChromeDriver"
            fi
        fi
    fi
fi

# 6. 创建必要目录
echo
echo "6. 创建项目目录..."
directories=("logs" "temp" "cache" "data" "emergency_backups" "monitoring" "errors/screenshots")
for dir in "${directories[@]}"; do
    mkdir -p "$dir"
done
print_success "项目目录创建完成"

# 7. 设置配置文件
echo
echo "7. 设置配置文件..."
if [ ! -f ".env" ]; then
    if [ -f ".env.example" ]; then
        cp .env.example .env
        print_success "创建.env配置文件"
        print_warning "请编辑.env文件，填入正确的配置信息"
    else
        print_warning ".env.example文件不存在"
    fi
else
    print_success ".env配置文件已存在"
fi

# 8. 设置执行权限
echo
echo "8. 设置执行权限..."
chmod +x install.sh
if [ -f "start.sh" ]; then
    chmod +x start.sh
fi
if [ -f "monitor.py" ]; then
    chmod +x monitor.py
fi
if [ -f "backup.py" ]; then
    chmod +x backup.py
fi
print_success "执行权限设置完成"

# 9. 测试安装
echo
echo "9. 测试安装..."
if $PYTHON_CMD -c "import selenium, pandas, fake_useragent; print('✅ 核心模块导入成功')" 2>/dev/null; then
    print_success "模块导入测试成功"
else
    print_error "模块导入测试失败"
fi

# 完成安装
echo
echo "================================================================"
echo "安装完成！"
echo "================================================================"
echo
echo "后续步骤:"
echo "1. 编辑 .env 文件，配置账号和代理信息"
echo "2. 运行测试: $PYTHON_CMD test_optimized_scraper.py"
echo "3. 运行爬虫: $PYTHON_CMD contactout.py"
echo "4. 或使用启动脚本: ./start.sh"
echo
echo "配置文件说明:"
echo "- .env: 环境变量配置（账号、代理等）"
echo "- config.json: 项目配置（爬取参数等）"
echo "- requirements.txt: Python依赖包列表"
echo
echo "管理命令:"
echo "- 性能监控: $PYTHON_CMD monitor.py"
echo "- 数据备份: $PYTHON_CMD backup.py"
echo "- 部署配置: $PYTHON_CMD deploy.py"
echo
echo "重要提醒:"
echo "- 请确保遵守网站使用条款"
echo "- 合理控制爬取频率"
echo "- 保护个人隐私和数据安全"
echo "================================================================"
