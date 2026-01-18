#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ContactOut 爬虫项目安装脚本
自动安装依赖、配置环境、检查系统要求
"""

import os
import sys
import subprocess
import platform
import shutil
from pathlib import Path

class ContactOutInstaller:
    def __init__(self):
        self.project_root = Path(__file__).parent
        self.python_version = sys.version_info
        self.platform = platform.system()
        
    def print_header(self):
        """打印安装程序头部信息"""
        print("=" * 60)
        print("ContactOut 爬虫项目安装程序")
        print("=" * 60)
        print(f"Python 版本: {self.python_version.major}.{self.python_version.minor}.{self.python_version.micro}")
        print(f"操作系统: {self.platform}")
        print(f"项目路径: {self.project_root}")
        print("=" * 60)
        
    def check_python_version(self):
        """检查Python版本"""
        print("\n1. 检查Python版本...")
        if self.python_version < (3, 8):
            print("❌ Python版本过低，需要Python 3.8或更高版本")
            print(f"当前版本: {self.python_version.major}.{self.python_version.minor}")
            return False
        else:
            print(f"✅ Python版本检查通过: {self.python_version.major}.{self.python_version.minor}")
            return True
            
    def check_pip(self):
        """检查pip是否可用"""
        print("\n2. 检查pip...")
        try:
            subprocess.run([sys.executable, "-m", "pip", "--version"], 
                         check=True, capture_output=True)
            print("✅ pip 可用")
            return True
        except subprocess.CalledProcessError:
            print("❌ pip 不可用，请先安装pip")
            return False
            
    def install_dependencies(self):
        """安装Python依赖包"""
        print("\n3. 安装Python依赖包...")
        requirements_file = self.project_root / "requirements.txt"
        
        if not requirements_file.exists():
            print("❌ requirements.txt 文件不存在")
            return False
            
        try:
            print("正在安装依赖包...")
            subprocess.run([
                sys.executable, "-m", "pip", "install", "-r", str(requirements_file)
            ], check=True)
            print("✅ 依赖包安装完成")
            return True
        except subprocess.CalledProcessError as e:
            print(f"❌ 依赖包安装失败: {e}")
            return False
            
    def check_chromedriver(self):
        """检查ChromeDriver"""
        print("\n4. 检查ChromeDriver...")
        
        # 检查系统PATH中是否有chromedriver
        if shutil.which("chromedriver"):
            print("✅ ChromeDriver 在系统PATH中找到")
            return True
            
        # 检查项目目录中是否有chromedriver
        possible_paths = [
            self.project_root / "chromedriver.exe",
            self.project_root / "chromedriver",
            self.project_root / "drivers" / "chromedriver.exe",
            self.project_root / "drivers" / "chromedriver"
        ]
        
        for path in possible_paths:
            if path.exists():
                print(f"✅ ChromeDriver 在项目目录中找到: {path}")
                return True
                
        print("⚠️  ChromeDriver 未找到")
        print("请下载ChromeDriver并:")
        print("1. 将其添加到系统PATH中，或")
        print("2. 将其放在项目根目录中")
        print("下载地址: https://chromedriver.chromium.org/")
        return False
        
    def create_directories(self):
        """创建必要的目录"""
        print("\n5. 创建项目目录...")
        directories = [
            "logs",
            "temp", 
            "cache",
            "data",
            "emergency_backups",
            "errors/screenshots",
            "monitoring"
        ]
        
        for dir_name in directories:
            dir_path = self.project_root / dir_name
            dir_path.mkdir(parents=True, exist_ok=True)
            print(f"✅ 创建目录: {dir_name}")
            
        return True
        
    def setup_config_files(self):
        """设置配置文件"""
        print("\n6. 设置配置文件...")
        
        # 检查.env文件
        env_file = self.project_root / ".env"
        env_example = self.project_root / ".env.example"
        
        if not env_file.exists() and env_example.exists():
            shutil.copy(env_example, env_file)
            print("✅ 创建 .env 配置文件")
            print("⚠️  请编辑 .env 文件，填入正确的配置信息")
        elif env_file.exists():
            print("✅ .env 配置文件已存在")
        else:
            print("⚠️  .env.example 文件不存在")
            
        return True
        
    def test_installation(self):
        """测试安装"""
        print("\n7. 测试安装...")
        
        try:
            # 测试导入主要模块
            import selenium
            import pandas
            import fake_useragent
            print("✅ 核心模块导入成功")
            
            # 测试Selenium WebDriver
            from selenium import webdriver
            from selenium.webdriver.chrome.options import Options
            
            options = Options()
            options.add_argument("--headless")
            options.add_argument("--no-sandbox")
            options.add_argument("--disable-dev-shm-usage")
            
            try:
                driver = webdriver.Chrome(options=options)
                driver.quit()
                print("✅ ChromeDriver 测试成功")
            except Exception as e:
                print(f"⚠️  ChromeDriver 测试失败: {e}")
                
            return True
            
        except ImportError as e:
            print(f"❌ 模块导入失败: {e}")
            return False
            
    def print_next_steps(self):
        """打印后续步骤"""
        print("\n" + "=" * 60)
        print("安装完成！后续步骤:")
        print("=" * 60)
        print("1. 编辑 .env 文件，配置账号和代理信息")
        print("2. 如果需要，修改 config.json 中的爬取参数")
        print("3. 运行测试脚本: python test_optimized_scraper.py")
        print("4. 运行主程序: python contactout.py")
        print("\n配置文件说明:")
        print("- .env: 环境变量配置（账号、代理等敏感信息）")
        print("- config.json: 项目配置（爬取参数、选择器等）")
        print("- requirements.txt: Python依赖包列表")
        print("\n重要提醒:")
        print("- 请确保遵守网站使用条款")
        print("- 合理控制爬取频率")
        print("- 保护个人隐私和数据安全")
        print("=" * 60)
        
    def run(self):
        """运行安装程序"""
        self.print_header()
        
        steps = [
            ("检查Python版本", self.check_python_version),
            ("检查pip", self.check_pip),
            ("安装依赖包", self.install_dependencies),
            ("检查ChromeDriver", self.check_chromedriver),
            ("创建目录", self.create_directories),
            ("设置配置文件", self.setup_config_files),
            ("测试安装", self.test_installation)
        ]
        
        failed_steps = []
        
        for step_name, step_func in steps:
            try:
                if not step_func():
                    failed_steps.append(step_name)
            except Exception as e:
                print(f"❌ {step_name} 执行失败: {e}")
                failed_steps.append(step_name)
                
        print("\n" + "=" * 60)
        print("安装结果:")
        print("=" * 60)
        
        if failed_steps:
            print(f"❌ {len(failed_steps)} 个步骤失败:")
            for step in failed_steps:
                print(f"  - {step}")
            print("\n请解决上述问题后重新运行安装程序")
        else:
            print("✅ 所有步骤完成!")
            self.print_next_steps()

def main():
    """主函数"""
    installer = ContactOutInstaller()
    installer.run()

if __name__ == "__main__":
    main()
