# ContactOut 多线程爬虫账号配置示例
# 请复制此文件内容到 contactout.py 中的 ACCOUNTS 列表

# 8个账号配置 - 请替换为您的真实账号信息
ACCOUNTS_EXAMPLE = [
    {"email": "dcsaonhp86402@outlook.com", "password": "123456"},      # 账号1 - 已配置
    {"email": "account2@outlook.com", "password": "password2"},       # 账号2 - 请替换
    {"email": "account3@outlook.com", "password": "password3"},       # 账号3 - 请替换
    {"email": "account4@outlook.com", "password": "password4"},       # 账号4 - 请替换
    {"email": "account5@outlook.com", "password": "password5"},       # 账号5 - 请替换
    {"email": "account6@outlook.com", "password": "password6"},       # 账号6 - 请替换
    {"email": "account7@outlook.com", "password": "password7"},       # 账号7 - 请替换
    {"email": "account8@outlook.com", "password": "password8"},       # 账号8 - 请替换
]

# 配置说明：
# 1. 每个线程将使用一个独立的账号
# 2. 确保所有账号都是有效的 ContactOut 账号
# 3. 建议使用不同的邮箱服务商以降低风险
# 4. 账号应该有足够的查询额度
# 5. 避免使用主要的工作账号

# 使用方法：
# 1. 将上面的 ACCOUNTS_EXAMPLE 内容复制到 contactout.py 中
# 2. 替换 ACCOUNTS 列表的内容
# 3. 填入您的真实账号信息
# 4. 保存文件并运行程序

# 示例替换代码：
"""
# 在 contactout.py 中找到 ACCOUNTS 列表，替换为：
ACCOUNTS = [
    {"email": "your_real_email1@gmail.com", "password": "your_real_password1"},
    {"email": "your_real_email2@yahoo.com", "password": "your_real_password2"},
    {"email": "your_real_email3@hotmail.com", "password": "your_real_password3"},
    {"email": "your_real_email4@outlook.com", "password": "your_real_password4"},
    {"email": "your_real_email5@gmail.com", "password": "your_real_password5"},
    {"email": "your_real_email6@yahoo.com", "password": "your_real_password6"},
    {"email": "your_real_email7@hotmail.com", "password": "your_real_password7"},
    {"email": "your_real_email8@outlook.com", "password": "your_real_password8"},
]
"""

# 安全提醒：
# - 不要在公共代码仓库中提交真实的账号信息
# - 建议使用环境变量或配置文件管理敏感信息
# - 定期更换账号密码
# - 监控账号使用情况，避免被封禁
