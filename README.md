# ContactOut 爬虫项目

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Selenium](https://img.shields.io/badge/Selenium-4.15+-green.svg)](https://selenium.dev/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

一个优化版的 ContactOut 个人资料爬取工具，具有高性能、易配置、支持代理等特性。

## ✨ 特性

- 🚀 **高性能**: 移除人为延迟，优化爬取速度
- 🔧 **易配置**: 完整的配置文件和环境变量支持
- 🌐 **代理支持**: 集成HTTP代理，支持认证
- 💾 **实时保存**: 数据实时保存，支持断点续传
- 🛡️ **安全可靠**: 反检测措施，数据备份机制
- 📊 **监控功能**: 性能监控和日志记录
- 🐳 **容器化**: 支持Docker部署
- 🔄 **自动化**: 完整的安装和部署脚本

## 📋 系统要求

- **Python**: 3.8 或更高版本
- **操作系统**: Windows 10+, macOS 10.14+, Ubuntu 18.04+
- **内存**: 至少 4GB RAM
- **存储**: 至少 1GB 可用空间
- **浏览器**: Chrome 或 Chromium

## 🚀 快速开始

### 自动安装

**Windows:**
```cmd
install.bat
```

**Linux/Mac:**
```bash
chmod +x install.sh
./install.sh
```

**Python脚本:**
```bash
python install.py
```

### 手动安装

1. **克隆项目**
   ```bash
   git clone <repository-url>
   cd contactout本地
   ```

2. **安装依赖**
   ```bash
   pip install -r requirements.txt
   ```

3. **配置环境**
   ```bash
   cp .env.example .env
   # 编辑 .env 文件，填入配置信息
   ```

4. **运行测试**
   ```bash
   python test_optimized_scraper.py
   ```

5. **启动爬虫**
   ```bash
   python contactout.py
   ```

## ⚙️ 配置

### 环境变量 (.env)

```bash
# 账号配置
ACCOUNT_EMAIL=your_email@example.com
ACCOUNT_PASSWORD=your_password

# 代理配置
PROXY_IP=xx.xx.xx.xx
PROXY_PORT=xxx
PROXY_USERNAME=xxxxxxxx
PROXY_PASSWORD=xxxxx

# 爬取配置
MAX_PAGES=999999
REQUEST_TIMEOUT=15
ENABLE_PROXY=true
```

### 项目配置 (config.json)

包含爬取参数、目标国家、姓氏列表、CSS选择器等详细配置。

## 📁 项目结构

```
contactout本地/
├── contactout.py              # 主程序
├── config.json               # 项目配置
├── requirements.txt          # Python依赖
├── .env.example             # 环境变量示例
├── .gitignore               # Git忽略文件
├── install.py               # Python安装脚本
├── install.bat              # Windows安装脚本
├── install.sh               # Linux/Mac安装脚本
├── deploy.py                # 部署脚本
├── test_optimized_scraper.py # 测试脚本
├── README.md                # 项目说明
├── README_优化版.md         # 优化版说明
├── PROJECT_SETUP.md         # 完整配置指南
├── start.bat                # Windows启动脚本
├── start.sh                 # Linux/Mac启动脚本
├── monitor.py               # 监控脚本
├── backup.py                # 备份脚本
├── docker-compose.yml       # Docker配置
├── Dockerfile               # Docker镜像
├── contactout-scraper.service # systemd服务
├── logs/                    # 日志目录
├── data/                    # 数据目录
├── temp/                    # 临时文件
├── cache/                   # 缓存目录
└── monitoring/              # 监控数据
```

## 🔧 使用方法

### 基本使用

```bash
# 直接运行
python contactout.py

# 使用启动脚本
./start.sh        # Linux/Mac
start.bat         # Windows
```

### 高级功能

```bash
# 性能监控
python monitor.py

# 数据备份
python backup.py

# 部署配置
python deploy.py
```

### Docker 部署

```bash
# 构建和运行
docker-compose up -d

# 查看日志
docker-compose logs -f

# 停止服务
docker-compose down
```

### 系统服务 (Linux)

```bash
# 安装服务
sudo cp contactout-scraper.service /etc/systemd/system/
sudo systemctl enable contactout-scraper
sudo systemctl start contactout-scraper

# 查看状态
sudo systemctl status contactout-scraper
```

## 📊 监控和维护

### 性能监控

```bash
# 实时监控
python monitor.py

# 查看监控数据
tail -f monitoring/performance.log
```

### 数据备份

```bash
# 手动备份
python backup.py

# 自动备份（cron）
0 2 * * * cd /path/to/project && python backup.py
```

### 日志管理

```bash
# 查看实时日志
tail -f logs/contactout.log

# 搜索错误
grep "ERROR" logs/contactout.log
```

## 🛠️ 故障排除

### 常见问题

1. **ChromeDriver 版本不匹配**
   - 检查Chrome版本: `google-chrome --version`
   - 下载对应版本: https://chromedriver.chromium.org/

2. **代理连接失败**
   - 检查代理配置
   - 测试代理连接: `curl --proxy http://user:pass@ip:port http://httpbin.org/ip`

3. **登录失败**
   - 验证账号密码
   - 检查账号状态
   - 确认网络连接

4. **内存不足**
   - 监控内存使用: `python monitor.py`
   - 调整配置参数
   - 增加系统内存

### 获取帮助

1. 查看详细文档: [PROJECT_SETUP.md](PROJECT_SETUP.md)
2. 运行测试脚本: `python test_optimized_scraper.py`
3. 检查配置文件: `.env` 和 `config.json`
4. 查看日志文件: `logs/contactout.log`

## 📈 性能优化

- ✅ 移除人为延迟和随机等待
- ✅ 优化数据提取算法
- ✅ 实现智能重试机制
- ✅ 支持并发处理（谨慎使用）
- ✅ 内存和CPU监控
- ✅ 缓存机制

## 🔒 安全特性

- 🛡️ 反检测措施
- 🔐 代理支持和轮换
- 🚫 User-Agent轮换
- 📝 敏感信息保护
- 🔄 自动重试和恢复
- 💾 数据备份和恢复

## 📄 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情。

## ⚠️ 免责声明

- 请遵守目标网站的使用条款和robots.txt
- 合理控制爬取频率，避免对服务器造成压力
- 保护个人隐私，不要滥用获取的数据
- 本工具仅供学习和研究使用

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📞 支持

如需技术支持，请：
1. 查看文档和FAQ
2. 运行测试脚本诊断问题
3. 提交详细的Issue报告

---

**注意**: 使用本工具前请确保您有合法的使用权限，并遵守相关法律法规。
