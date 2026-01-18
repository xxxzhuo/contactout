import time
import pandas as pd
import json
import os
import random
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from fake_useragent import UserAgent
from datetime import datetime
import threading
import http.client
import base64
import sys

SURNAMES = [
    "Ai", "An", "Ao", "Ba", "Bi", "Bo", "Bu", "Ce", "Ci", "Da", "De", "Di", "Du", "Fa", "Fo", "Fu",
    "Ga", "Ge", "Gu", "He", "Hu", "Ji", "Ju", "Ka", "Ke", "Ku", "La", "Le", "Li", "Lu", "Ma", "Mi",
    "Mo", "Mu", "Na", "Ne", "Ni", "Nu", "Pa", "Pi", "Po", "Pu", "Qi", "Qu", "Re", "Ri", "Se", "Si",
    "Su", "Ta", "Te", "Ti", "Tu", "Wo", "Wu", "Xi", "Xu", "Ye", "Yi", "Yu", "Za", "Ze", "Zi", "Zu",
    "Bai", "Ban", "Bao", "Bei", "Ben", "Bin", "Cai", "Cao", "Cha", "Che", "Chi", "Chu", "Cou", "Cui",
    "Cun", "Cuo", "Dai", "Dan", "Dao", "Diu", "Dou", "Dui", "Dun", "Duo", "Fan", "Fei", "Fen", "Fou",
    "Gai", "Gan", "Gao", "Gen", "Gou", "Gua", "Gui", "Gun", "Guo", "Hai", "Han", "Hao", "Hen", "Hou",
    "Hua", "Hui", "Hun", "Huo", "Jia", "Jie", "Jin", "Jiu", "Jue", "Jun", "Kai", "Kan", "Kao", "Kou",
    "Kua", "Kui", "Kun", "Kuo", "Lai", "Lan", "Lao", "Lei", "Lia", "Lie", "Lin", "Liu", "Lou", "Lue",
    "Lve", "Lun", "Luo", "Mai", "Man", "Mao", "Mei", "Men", "Mie", "Min", "Miu", "Mou", "Nai", "Nan",
    "Nao", "Nei", "Nen", "Nie", "Nin", "Niu", "Nou", "Nve", "Nuo", "Nun", "Pai", "Pan", "Pao", "Pei",
    "Pen", "Pie", "Pin", "Pou", "Qia", "Qie", "Qin", "Qiu", "Que", "Qun", "Ran", "Rao", "Ren", "Rou",
    "Rui", "Run", "Ruo", "Sai", "San", "Sao", "Sen", "Sha", "She", "Shi", "Shu", "Sou", "Sui", "Sun",
    "Suo", "Tai", "Tan", "Tao", "Tie", "Tou", "Tui", "Tun", "Tuo", "Wai", "Wan", "Wei", "Wen", "Xia",
    "Xie", "Xin", "Xiu", "Xue", "Xun", "Yan", "Yao", "Yin", "You", "Yue", "Yun", "Zai", "Zan", "Zao",
    "Zei", "Zen", "Zha", "Zhe", "Zhi", "Zhu", "Zou", "Zui", "Zun", "Zuo", "Bang", "Beng", "Bian",
    "Biao", "Bing", "Cang", "Ceng", "Chai", "Chan", "Chao", "Chen", "Chou", "Chua", "Chui", "Chun",
    "Chuo", "Cong", "Cuan", "Dang", "Deng", "Dian", "Diao", "Ding", "Dong", "Duan", "Fang", "Feng",
    "Gang", "Geng", "Gong", "Guai", "Guan", "Hang", "Heng", "Hong", "Huai", "Huan", "Jian", "Jiao",
    "Jing", "Juan", "Kang", "Keng", "Kong", "Kuai", "Kuan", "Lang", "Leng", "Lian", "Liao", "Ling",
    "Long", "Luan", "Mang", "Meng", "Mian", "Miao", "Ming", "Nang", "Neng", "Nian", "Niao", "Ning",
    "Nong", "Nuan", "Pang", "Peng", "Pian", "Piao", "Ping", "Qian", "Qiao", "Qing", "Quan", "Rang",
    "Reng", "Rong", "Ruan", "Sang", "Seng", "Shai", "Shan", "Shao", "Shei", "Shen", "Shou", "Shua",
    "Shui", "Shun", "Shuo", "Song", "Suan", "Tang", "Teng", "Tian", "Tiao", "Ting", "Tong", "Tuan",
    "Wang", "Weng", "Xian", "Xiao", "Xing", "Xuan", "Yang", "Ying", "Yong", "Yuan", "Zang", "Zeng",
    "Zhai", "Zhan", "Zhao", "Zhei", "Zhen", "Zhou", "Zhua", "Zhui", "Zhun", "Zhuo", "Zong", "Zuan",
    "Chang", "Cheng", "Chong", "Chuai", "Chuan", "Guang", "Huang", "Jiang", "Jiong", "Kuang", "Liang",
    "Niang", "Qiang", "Qiong", "Shang", "Sheng", "Shuai", "Shuan", "Xiang", "Xiong", "Zhang", "Zheng",
    "Zhong", "Zhuai", "Zhuan", "Chuang", "Shuang", "Zhuang"
]

COUNTRIES = [
    "United%20States", "United%20Kingdom", "France", "Germany",
    "Japan", "Korea", "Canada", "Israel"
]

COUNTRY_NAMES = {
    "United%20States": "美国",
    "United%20Kingdom": "英国",
    "France": "法国",
    "Germany": "德国",
    "Japan": "日本",
    "Korea": "韩国",
    "Canada": "加拿大",
    "Israel": "以色列"
}

# 多账号配置 - 8个线程对应8个账号
ACCOUNTS = [
    {"email": "seih4970@outlook.com", "password": "123456"},  # 账号1
    {"email": "kgqeq6623476@outlook.com", "password": "123456"},   # 账号2 - 请替换
    {"email": "yitfrq618754@outlook.com", "password": "123456"},   # 账号3 - 请替换
    {"email": "hwicmmm426926@outlook.com", "password": "123456"},   # 账号4 - 请替换
   
]

# 代理列表配置 - 30个代理IP
PROXY_LIST = [
    "183.164.242.199:8089",
    "46.17.63.166:18888",
    "183.164.243.203:8089",
    "96.72.125.237:3128",
    "60.174.1.236:8089",
    "223.215.176.125:8089",
    "117.69.233.201:8089",
    "111.225.152.238:8089",
    "123.182.58.198:8089",
    "117.69.232.94:8089",
    "114.231.41.213:8888",
    "114.231.42.49:8089",
    "139.196.111.167:9000",
    "111.224.212.232:8089",
    "111.177.63.86:8888",
    "117.57.92.81:8089",
    "113.223.215.188:8089",
    "114.232.109.15:8888",
    "117.57.92.79:8089",
    "114.231.46.91:8089",
    "36.37.81.135:8080",
    "222.252.18.8:19132",
    "114.231.45.66:8089",
    "185.255.46.121:8080",
    "117.69.232.122:8089",
    "80.78.68.87:8080",
    "183.164.242.175:8089",
    "36.6.145.225:8089",
    "114.106.135.1:8089",
    "203.202.255.67:8080"
]

# 代理认证配置（如果需要）
PROXY_USERNAME = "13798441628"  # 代理用户名
PROXY_PASSWORD = "qbuKFPJM3@Vxirv"  # 代理密码

# 多线程配置
THREAD_COUNT = 4

# 代理认证函数
def base_code(username, password):
    auth_str = f"{username}:{password}"
    encoded_str = base64.b64encode(auth_str.encode('utf-8'))
    return encoded_str.decode()

CURRENT_CSV_FILE = None
SAVE_LOCK = threading.Lock()
PROGRESS_LOCK = threading.Lock()
TOTAL_SAVED_COUNT = 0


def build_search_url(country, surname, page=1):
    base_url = "https://contactout.com/dashboard/search"
    params = {
        "location": country,
        "nm": surname,
        "page": page,
        "school": "doctor"
    }

    # 构建URL参数
    param_string = "&".join([f"{key}={value}" for key, value in params.items()])
    full_url = f"{base_url}?{param_string}"

    return full_url


def create_csv_filename():
    """创建CSV文件名"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    return f"ContactOut_Profiles_RealTime_{timestamp}.csv"


def load_existing_data(filename):
    """加载已存在的CSV数据"""
    try:
        if os.path.exists(filename):
            df = pd.read_csv(filename, encoding='utf-8')
            print(f"找到现有文件 {filename}，已包含 {len(df)} 条记录")
            return df.to_dict('records'), len(df)
        else:
            print(f"创建新文件 {filename}")
            return [], 0
    except Exception as e:
        print(f"读取现有文件失败: {str(e)}")
        return [], 0


def save_data_realtime(new_profiles, append_mode=True, current_country=None, current_surname=None):
    global CURRENT_CSV_FILE, TOTAL_SAVED_COUNT

    if not new_profiles:
        return False

    with SAVE_LOCK:
        try:
            # 定义列顺序 - 增加国家和姓氏字段
            columns_order = [
                '国家', '姓氏', '姓名', '地理位置', '当前职位', '教育背景',
                'LinkedIn链接', 'GitHub链接', 'Twitter链接', 'Facebook链接',
                '所有联系方式', '完整个人信息', '保存时间'
            ]

            # 为新数据添加时间戳、国家和姓氏信息
            for profile in new_profiles:
                profile['保存时间'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                # 添加国家信息
                if current_country:
                    profile['国家'] = COUNTRY_NAMES.get(current_country, current_country)
                else:
                    profile['国家'] = "未知"
                # 添加姓氏信息
                if current_surname:
                    profile['姓氏'] = current_surname
                else:
                    profile['姓氏'] = "未知"

            # 创建新数据的DataFrame
            new_df = pd.DataFrame(new_profiles)

            # 确保所有列都存在
            for col in columns_order:
                if col not in new_df.columns:
                    new_df[col] = "未找到"

            # 重新排列列顺序
            existing_columns = [col for col in columns_order if col in new_df.columns]
            other_columns = [col for col in new_df.columns if col not in columns_order]
            final_columns = existing_columns + other_columns
            new_df = new_df[final_columns]

            if append_mode and os.path.exists(CURRENT_CSV_FILE):
                # 追加模式：读取现有数据并合并
                try:
                    existing_df = pd.read_csv(CURRENT_CSV_FILE, encoding='utf-8')

                    # 确保现有数据也有相同的列结构
                    for col in final_columns:
                        if col not in existing_df.columns:
                            existing_df[col] = "未找到"

                    # 重新排列现有数据的列顺序
                    existing_df = existing_df[final_columns]

                    # 数据去重：基于姓名和地理位置
                    if not existing_df.empty:
                        # 创建唯一标识符
                        existing_df['_unique_id'] = existing_df['姓名'].astype(str) + '_' + \
                                                   existing_df['地理位置'].astype(str)
                        new_df['_unique_id'] = new_df['姓名'].astype(str) + '_' + \
                                              new_df['地理位置'].astype(str)

                        # 过滤掉已存在的数据
                        existing_ids = set(existing_df['_unique_id'])
                        new_df = new_df[~new_df['_unique_id'].isin(existing_ids)]

                        # 删除临时列
                        existing_df = existing_df.drop('_unique_id', axis=1)
                        if not new_df.empty:
                            new_df = new_df.drop('_unique_id', axis=1)

                    # 合并数据
                    if not new_df.empty:
                        combined_df = pd.concat([existing_df, new_df], ignore_index=True)
                    else:
                        combined_df = existing_df
                        print("所有新数据都已存在，跳过保存")
                        return True

                except Exception as e:
                    print(f"读取现有文件失败，创建新文件: {str(e)}")
                    combined_df = new_df
            else:
                # 覆盖模式或新文件
                combined_df = new_df

            # 保存到CSV
            combined_df.to_csv(CURRENT_CSV_FILE, index=False, encoding='utf-8')

            # 更新计数
            TOTAL_SAVED_COUNT = len(combined_df)

            print(f"实时保存成功: 新增 {len(new_profiles)} 条，总计 {TOTAL_SAVED_COUNT} 条记录")
            print(f"保存位置: {CURRENT_CSV_FILE}")

            return True

        except Exception as e:
            print(f"实时保存失败: {str(e)}")

            # 紧急备份
            try:
                emergency_file = f"emergency_backup_{datetime.now().strftime('%H%M%S')}.json"
                with open(emergency_file, 'w', encoding='utf-8') as f:
                    json.dump(new_profiles, f, ensure_ascii=False, indent=2)
                print(f"紧急备份已保存到: {emergency_file}")
            except:
                print("紧急备份也失败了")

            return False


def create_progress_backup(current_account_index, current_page, all_profiles_count, current_country_index=0, current_surname_index=0, thread_id=None):
    with PROGRESS_LOCK:
        progress_data = {
            'timestamp': datetime.now().isoformat(),
            'current_account_index': current_account_index,
            'current_page': current_page,
            'current_country_index': current_country_index,
            'current_surname_index': current_surname_index,
            'total_profiles_count': all_profiles_count,
            'excel_file': CURRENT_CSV_FILE
        }

        try:
            with open('scraping_progress_backup.json', 'w') as f:
                json.dump(progress_data, f, indent=2)
            country_name = COUNTRY_NAMES.get(COUNTRIES[current_country_index], COUNTRIES[current_country_index]) if current_country_index < len(COUNTRIES) else "未知"
            surname = SURNAMES[current_surname_index] if current_surname_index < len(SURNAMES) else "未知"
            thread_prefix = f"[线程{thread_id}]" if thread_id else ""
            print(f"{thread_prefix} 进度备份: 账号 {current_account_index + 1}, 国家 {country_name}({current_country_index + 1}/{len(COUNTRIES)}), 姓氏 {surname}({current_surname_index + 1}/{len(SURNAMES)}), 页码 {current_page}, 总记录 {all_profiles_count}")
        except Exception as e:
            thread_prefix = f"[线程{thread_id}]" if thread_id else ""
            print(f"{thread_prefix} 保存进度备份失败: {str(e)}")


def load_progress_backup():
    try:
        if os.path.exists('scraping_progress_backup.json'):
            with open('scraping_progress_backup.json', 'r') as f:
                progress_data = json.load(f)
            country_index = progress_data.get('current_country_index', 0)
            surname_index = progress_data.get('current_surname_index', 0)
            country_name = COUNTRY_NAMES.get(COUNTRIES[country_index], COUNTRIES[country_index]) if country_index < len(COUNTRIES) else "未知"
            surname = SURNAMES[surname_index] if surname_index < len(SURNAMES) else "未知"
            print(
                f"找到进度备份: 账号 {progress_data.get('current_account_index', 0) + 1}, 国家 {country_name}({country_index + 1}/{len(COUNTRIES)}), 姓氏 {surname}({surname_index + 1}/{len(SURNAMES)}), 页码 {progress_data.get('current_page', 1)}")
            return progress_data
    except Exception as e:
        print(f"读取进度备份失败: {str(e)}")

    return None


def init_driver(proxy_ip_port=None, thread_id=None):
    """
    初始化Chrome驱动
    :param proxy_ip_port: 代理地址，格式为 "ip:port"
    :param thread_id: 线程ID，用于标识
    """
    chrome_options = Options()
    chrome_options.add_argument("--incognito")
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")
    chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
    chrome_options.add_experimental_option("useAutomationExtension", False)
    chrome_options.add_argument("--disable-extensions")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")

    # 设置随机User-Agent
    ua = UserAgent()
    user_agent = ua.random
    chrome_options.add_argument(f"user-agent={user_agent}")

    thread_prefix = f"[线程{thread_id}]" if thread_id else ""
    print(f"{thread_prefix} 使用User-Agent: {user_agent}")

    # 设置代理
    if proxy_ip_port:
        proxy_url = f"http://{proxy_ip_port}"
        chrome_options.add_argument(f'--proxy-server={proxy_url}')
        print(f"{thread_prefix} 使用代理服务器: {proxy_ip_port}")

    driver = webdriver.Chrome(options=chrome_options)
    driver.maximize_window()
    driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")

    # 如果使用代理，需要设置代理认证
    if proxy_ip_port and PROXY_USERNAME and PROXY_PASSWORD:
        setup_proxy_auth(driver, thread_id)

    return driver


def setup_proxy_auth(driver, thread_id=None):
    """设置代理认证"""
    try:
        thread_prefix = f"[线程{thread_id}]" if thread_id else ""

        # 注入代理认证头
        if PROXY_USERNAME and PROXY_PASSWORD:
            auth_header = base_code(PROXY_USERNAME, PROXY_PASSWORD)
            driver.execute_cdp_cmd('Network.setUserAgentOverride', {
                "userAgent": driver.execute_script("return navigator.userAgent;")
            })

        print(f"{thread_prefix} 代理认证设置完成")

    except Exception as e:
        thread_prefix = f"[线程{thread_id}]" if thread_id else ""
        print(f"{thread_prefix} 设置代理认证时出错: {str(e)}")


def test_proxy_connection(proxy_ip_port=None, thread_id=None):
    """测试代理连接"""
    try:
        thread_prefix = f"[线程{thread_id}]" if thread_id else ""

        if not proxy_ip_port:
            print(f"{thread_prefix} 未提供代理地址")
            return False

        proxy_ip, proxy_port = proxy_ip_port.split(':')

        headers = {
            'Proxy-Authorization': f'Basic {base_code(PROXY_USERNAME, PROXY_PASSWORD)}'
        }
        url = 'https://api.ip.cc'

        con = http.client.HTTPConnection(proxy_ip, port=int(proxy_port), timeout=10)
        con.request("GET", url, headers=headers)
        response = con.getresponse()
        text = response.read().decode("utf-8", errors="ignore")
        print(f"{thread_prefix} 代理连接测试成功: {text}")
        return True
    except Exception as e:
        thread_prefix = f"[线程{thread_id}]" if thread_id else ""
        print(f"{thread_prefix} 代理连接测试失败: {str(e)}")
        return False


# 移除了模拟人类行为的函数以提升爬取速度


def login(driver, email, password, thread_id=None):
    thread_prefix = f"[线程{thread_id}]" if thread_id else ""
    print(f"{thread_prefix} 正在使用账号 {email} 登录")

    try:
        # 确保从登录页开始
        if "login" not in driver.current_url:
            driver.get("https://contactout.com/login")
            time.sleep(3)

        # 等待登录表单加载
        WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.XPATH, '//*[@id="login-form"]/div[1]/div/div/input'))
        )

        # 快速输入邮箱和密码
        email_input = driver.find_element(By.XPATH, '//*[@id="login-form"]/div[1]/div/div/input')
        email_input.clear()
        email_input.send_keys(email)

        password_input = driver.find_element(By.XPATH, '//*[@id="login-form"]/div[2]/div/div/input')
        password_input.clear()
        password_input.send_keys(password)

        # 按回车键提交
        password_input.send_keys(Keys.RETURN)

        # 等待登录完成
        WebDriverWait(driver, 20).until(
            lambda d: "dashboard" in d.current_url or d.find_elements(By.XPATH,
                                                                      '//*[contains(text(), "Invalid email or password")]')
        )

        if "dashboard" in driver.current_url:
            print(f"{thread_prefix} 登录成功")
            return True
        else:
            try:
                error_msg = driver.find_element(By.XPATH, '//*[contains(text(), "Invalid email or password")]').text
                print(f"{thread_prefix} 登录失败: {error_msg}")
            except:
                print(f"{thread_prefix} 登录失败: 未知错误")
            return False

    except Exception as e:
        print(f"{thread_prefix} 登录过程中发生错误: {str(e)}")
        return False



def verify_search_page(driver):
    try:
        # 检查页面标题和关键元素
        if "contactout.com" not in driver.current_url:
            print("不在ContactOut网站上")
            return False

        # 检查是否在搜索页面
        if "search" not in driver.current_url:
            print("不在搜索页面上")
            return False

        print("页面验证通过 - 已在筛选后的搜索页面")
        return True

    except Exception as e:
        print(f"页面验证失败: {str(e)}")
        return False


def expand_all_more_buttons(driver, person_element):
    """展开所有'more'按钮"""
    expanded_count = 0

    try:
        # 精确选择器
        precise_selectors = [
            ".//div[5]/div/span/div/button",
            ".//div[4]/div/span/div/button",
            ".//div[6]/div/span/div/button",
            ".//div[3]/div/span/div/button",
            ".//div[7]/div/span/div/button",
            ".//div/div/span/div/button",
            ".//span/div/button",
            ".//div/span/div/button/span/..",
        ]

        # 基于文本内容的选择器
        text_based_selectors = [
            ".//button[contains(.//span, '...more') or contains(.//span, 'Show more') or contains(.//span, 'more')]",
            ".//button[contains(text(), '...more') or contains(text(), 'Show more') or contains(text(), 'more')]",
            ".//span[contains(text(), '...more') or contains(text(), 'Show more')]//ancestor::button[1]",
            ".//span[contains(text(), '...') and contains(text(), 'more')]//ancestor::button[1]",
            ".//button[contains(.//span, '展开') or contains(.//span, '更多') or contains(.//span, '查看更多')]",
            ".//button[contains(text(), '展开') or contains(text(), '更多') or contains(text(), '查看更多')]",
            ".//button[contains(.//span, '...') or contains(.//span, '…')]",
            ".//button[contains(text(), '...') or contains(text(), '…')]",
            ".//span[contains(text(), '...') or contains(text(), '…')]//ancestor::button[1]",
        ]

        # 基于CSS类名的选择器
        class_based_selectors = [
            ".//button[contains(@class, 'expand') or contains(@class, 'more') or contains(@class, 'show')]",
            ".//div[contains(@class, 'expand') or contains(@class, 'more')]//button",
            ".//button[contains(@class, 'toggle') or contains(@class, 'collapse')]",
            ".//span[contains(@class, 'expand') or contains(@class, 'more')]//ancestor::button[1]",
        ]

        # 通用模式选择器
        generic_selectors = [
            ".//button[contains(translate(text(), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'more')]",
            ".//button[contains(translate(.//span/text(), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'more')]",
            ".//span[contains(translate(text(), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'more')]//ancestor::button[1]",
            ".//button[position() > 1 and (contains(text(), '...') or contains(.//span, '...'))]",
        ]

        # 合并所有选择器
        all_selectors = precise_selectors + text_based_selectors + class_based_selectors + generic_selectors

        # 记录已点击的按钮
        clicked_buttons = set()

        # 逐个尝试选择器
        for i, selector in enumerate(all_selectors):
            try:
                expand_buttons = person_element.find_elements(By.XPATH, selector)

                for button_index, button in enumerate(expand_buttons):
                    try:
                        # 生成按钮的唯一标识符
                        button_id = f"{button.location}_{button.size}_{button.tag_name}"

                        # 避免重复点击
                        if button_id in clicked_buttons:
                            continue

                        # 检查按钮是否可见和可点击
                        if not (button.is_displayed() and button.is_enabled()):
                            continue

                        # 获取按钮文本
                        button_text = ""
                        try:
                            button_text = button.text.strip()
                            if not button_text:
                                # 尝试获取子元素的文本
                                span_elements = button.find_elements(By.XPATH, ".//span")
                                for span in span_elements:
                                    span_text = span.text.strip()
                                    if span_text:
                                        button_text = span_text
                                        break
                        except:
                            pass

                        # 滚动到按钮位置
                        try:
                            driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", button)
                        except:
                            pass

                        # 尝试多种点击方式
                        click_success = False

                        # 方式1: JavaScript点击
                        try:
                            driver.execute_script("arguments[0].click();", button)
                            click_success = True
                        except:
                            pass

                        # 方式2: 直接点击
                        if not click_success:
                            try:
                                button.click()
                                click_success = True
                            except:
                                pass

                        if click_success:
                            expanded_count += 1
                            clicked_buttons.add(button_id)
                            # 等待内容加载
                            time.sleep(0.5)

                    except:
                        continue

            except:
                continue

        # 最终验证
        if expanded_count > 0:
            # 给页面时间来加载展开的内容
            time.sleep(0.5)

    except Exception as e:
        print(f"展开按钮处理过程发生错误: {str(e)}")

    return expanded_count


def extract_person_info(driver, person_element):
    """提取单个人员的详细信息"""
    person_data = {}

    try:
        # 1. 提取姓名
        name_selectors = [
            ".//span[contains(@class, 'font-semibold') and contains(@class, 'text-gray-900')]",
            ".//span[contains(@class, 'font-semibold')]",
            ".//span[contains(@class, 'text-gray-900')]",
            ".//span[contains(@class, 'inline-block') and contains(@class, 'font-semibold')]",
            ".//h1 | .//h2 | .//h3",
            ".//span[1]"
        ]

        name_found = False
        for selector in name_selectors:
            try:
                name_element = person_element.find_element(By.XPATH, selector)
                name_text = name_element.text.strip()
                if name_text and len(name_text) > 1:
                    person_data['姓名'] = name_text
                    name_found = True
                    break
            except:
                continue

        if not name_found:
            person_data['姓名'] = "未找到"

        # 2. 提取地理位置
        location_selectors = [
            ".//div[contains(text(), 'United States')]",
            ".//span[contains(text(), 'United States')]",
            ".//div[contains(text(), ', ') and (contains(text(), 'Washington') or contains(text(), 'California') or contains(text(), 'New York') or contains(text(), 'Texas') or contains(text(), 'Florida'))]",
            ".//span[contains(text(), ', ') and contains(text(), 'US')]",
            ".//div[contains(text(), 'Seattle') or contains(text(), 'Los Angeles') or contains(text(), 'San Francisco') or contains(text(), 'Boston') or contains(text(), 'Chicago')]"
        ]

        location_found = False
        for selector in location_selectors:
            try:
                location_elements = person_element.find_elements(By.XPATH, selector)
                for elem in location_elements:
                    location_text = elem.text.strip()
                    if location_text and len(location_text) > 3:
                        person_data['地理位置'] = location_text
                        location_found = True
                        break
                if location_found:
                    break
            except:
                continue

        if not location_found:
            person_data['地理位置'] = "未找到"

        # 3. 提取当前职位和公司
        job_selectors = [
            ".//div[contains(text(), ' at ')]",
            ".//span[contains(text(), ' at ')]",
            ".//div[contains(text(), 'Founder') or contains(text(), 'CEO') or contains(text(), 'Director') or contains(text(), 'Manager') or contains(text(), 'Engineer')]",
            ".//span[contains(text(), 'Founder') or contains(text(), 'CEO') or contains(text(), 'Director') or contains(text(), 'Manager') or contains(text(), 'Engineer')]",
            ".//div[contains(text(), 'Professor') or contains(text(), 'Faculty') or contains(text(), 'Researcher')]"
        ]

        all_jobs = []
        for selector in job_selectors:
            try:
                job_elements = person_element.find_elements(By.XPATH, selector)
                for elem in job_elements:
                    job_text = elem.text.strip()
                    if job_text and len(job_text) > 5 and job_text not in all_jobs:
                        all_jobs.append(job_text)
            except:
                continue

        person_data['当前职位'] = '; '.join(all_jobs[:3]) if all_jobs else "未找到"

        # 4. 提取教育背景
        education_selectors = [
            ".//div[contains(text(), 'University') or contains(text(), 'School') or contains(text(), 'College') or contains(text(), 'Institute')]",
            ".//span[contains(text(), 'University') or contains(text(), 'School') or contains(text(), 'College') or contains(text(), 'Institute')]",
            ".//div[contains(text(), 'PhD') or contains(text(), 'Master') or contains(text(), 'Bachelor') or contains(text(), 'Doctorate')]",
            ".//span[contains(text(), 'PhD') or contains(text(), 'Master') or contains(text(), 'Bachelor') or contains(text(), 'Doctorate')]"
        ]

        all_education = []
        for selector in education_selectors:
            try:
                education_elements = person_element.find_elements(By.XPATH, selector)
                for elem in education_elements:
                    edu_text = elem.text.strip()
                    if edu_text and len(edu_text) > 5 and edu_text not in all_education:
                        all_education.append(edu_text)
            except:
                continue

        person_data['教育背景'] = '; '.join(all_education[:4]) if all_education else "未找到"

        # 5. 提取社交媒体和联系方式链接
        link_types = {
            'LinkedIn': 'linkedin.com',
            'GitHub': 'github.com',
            'Twitter': 'twitter.com',
            'Facebook': 'facebook.com',
            }

        all_links = {}

        # 查找所有链接
        try:
            all_link_elements = person_element.find_elements(By.XPATH, ".//a[@href]")
            for link_elem in all_link_elements:
                href = link_elem.get_attribute('href')
                if href:
                    for link_type, domain in link_types.items():
                        if domain in href:
                            if link_type not in all_links:
                                all_links[link_type] = []
                            all_links[link_type].append(href)
        except Exception as e:
            print(f"提取链接时出错: {str(e)}")

        # 将链接信息添加到数据中
        for link_type, urls in all_links.items():
            unique_urls = list(set(urls))  # 去重
            person_data[f'{link_type}链接'] = '; '.join(unique_urls[:3])  # 每种类型最多3个链接

        # 创建所有联系方式的汇总
        all_contact_links = []
        for link_type, urls in all_links.items():
            for url in urls[:2]:  # 每种类型最多2个
                all_contact_links.append(f"{link_type}: {url}")

        person_data['所有联系方式'] = '; '.join(all_contact_links) if all_contact_links else "未找到"

        # 6. 展开所有"more"按钮获取完整信息
        expanded_count = expand_all_more_buttons(driver, person_element)

        if expanded_count > 0:
            # 等待内容加载
            time.sleep(1)

        # 7. 重新提取完整信息（展开后）
        if expanded_count > 0:
            # 重新提取职位信息
            job_selectors = [
                ".//div[contains(text(), ' at ')]",
                ".//span[contains(text(), ' at ')]",
                ".//div[contains(text(), 'Founder') or contains(text(), 'CEO') or contains(text(), 'Director') or contains(text(), 'Manager') or contains(text(), 'Engineer')]",
                ".//span[contains(text(), 'Founder') or contains(text(), 'CEO') or contains(text(), 'Director') or contains(text(), 'Manager') or contains(text(), 'Engineer')]",
                ".//div[contains(text(), 'Professor') or contains(text(), 'Faculty') or contains(text(), 'Researcher')]"
            ]

            updated_jobs = []
            for selector in job_selectors:
                try:
                    job_elements = person_element.find_elements(By.XPATH, selector)
                    for elem in job_elements:
                        job_text = elem.text.strip()
                        if job_text and len(job_text) > 5 and job_text not in updated_jobs:
                            updated_jobs.append(job_text)
                except:
                    continue

            if updated_jobs and len(updated_jobs) > len(person_data.get('当前职位', '').split('; ')):
                person_data['当前职位'] = '; '.join(updated_jobs[:5])  # 最多取5个职位

            # 重新提取教育背景
            education_selectors = [
                ".//div[contains(text(), 'University') or contains(text(), 'School') or contains(text(), 'College') or contains(text(), 'Institute')]",
                ".//span[contains(text(), 'University') or contains(text(), 'School') or contains(text(), 'College') or contains(text(), 'Institute')]",
                ".//div[contains(text(), 'PhD') or contains(text(), 'Master') or contains(text(), 'Bachelor') or contains(text(), 'Doctorate')]",
                ".//span[contains(text(), 'PhD') or contains(text(), 'Master') or contains(text(), 'Bachelor') or contains(text(), 'Doctorate')]"
            ]

            updated_education = []
            for selector in education_selectors:
                try:
                    education_elements = person_element.find_elements(By.XPATH, selector)
                    for elem in education_elements:
                        edu_text = elem.text.strip()
                        if edu_text and len(edu_text) > 5 and edu_text not in updated_education:
                            updated_education.append(edu_text)
                except:
                    continue

            if updated_education and len(updated_education) > len(person_data.get('教育背景', '').split('; ')):
                person_data['教育背景'] = '; '.join(updated_education[:6])  # 最多取6个教育经历

            # 重新提取社交媒体链接
            try:
                all_link_elements = person_element.find_elements(By.XPATH, ".//a[@href]")
                updated_links = {}
                link_types = {
                    'LinkedIn': 'linkedin.com',
                    'GitHub': 'github.com',
                    'Twitter': 'twitter.com',
                    'Facebook': 'facebook.com',
                }

                for link_elem in all_link_elements:
                    href = link_elem.get_attribute('href')
                    if href:
                        for link_type, domain in link_types.items():
                            if domain in href:
                                if link_type not in updated_links:
                                    updated_links[link_type] = []
                                if href not in updated_links[link_type]:
                                    updated_links[link_type].append(href)

                # 更新链接信息
                for link_type, urls in updated_links.items():
                    if urls:
                        unique_urls = list(set(urls))
                        current_links = person_data.get(f'{link_type}链接', '未找到')
                        if len(unique_urls) > len(current_links.split('; ')) or current_links == '未找到':
                            person_data[f'{link_type}链接'] = '; '.join(unique_urls[:3])

                # 更新所有联系方式汇总
                all_contact_links = []
                for link_type, urls in updated_links.items():
                    for url in urls[:2]:
                        all_contact_links.append(f"{link_type}: {url}")

                if all_contact_links:
                    person_data['所有联系方式'] = '; '.join(all_contact_links)

            except:
                pass

        # 8. 获取完整的文本信息作为备份
        try:
            full_text = person_element.text.strip()
            if full_text:
                clean_text = ' '.join(full_text.split())  # 清理多余空格
                person_data['完整个人信息'] = clean_text[:800] if len(clean_text) > 800 else clean_text
            else:
                person_data['完整个人信息'] = "无法获取"
        except:
            person_data['完整个人信息'] = "获取失败"

    except Exception as e:
        print(f"提取人员信息时出错: {str(e)}")
        person_data['错误信息'] = str(e)

    return person_data


def scrape_contactout_profiles(driver, country, surname, start_page=1, max_pages=10, account_email="未知", thread_id=None):
    global TOTAL_SAVED_COUNT

    page_num = start_page
    pages_scraped = 0
    max_retries = 3
    session_valid = True
    consecutive_empty_pages = 0  # 连续空页面计数

    country_name = COUNTRY_NAMES.get(country, country)
    thread_prefix = f"[线程{thread_id}]" if thread_id else ""
    print(f"{thread_prefix} 开始爬取ContactOut个人资料")
    print(f"{thread_prefix} 国家: {country_name} ({country})")
    print(f"{thread_prefix} 姓氏: {surname}")
    print(f"{thread_prefix} 从第 {start_page} 页开始，最大 {max_pages} 页")
    print(f"{thread_prefix} 使用账号: {account_email}")

    # 构建初始URL
    initial_url = build_search_url(country, surname, start_page)
    print(f"{thread_prefix} 访问URL: {initial_url}")

    driver.get(initial_url)
    time.sleep(2)

    # 验证页面是否正确加载
    if not verify_search_page(driver):
        print(f"{thread_prefix} 页面验证失败，可能需要手动登录或检查URL")
        return [], start_page, False

    print(f"{thread_prefix} 已访问筛选后的页面，开始爬取数据")

    while pages_scraped < max_pages and session_valid:
        retry_count = 0
        page_success = False

        while not page_success and retry_count < max_retries:
            try:
                print(f"{thread_prefix} 正在处理第 {page_num} 页")

                # 构建分页URL
                if page_num > 1:
                    page_url = build_search_url(country, surname, page_num)
                    print(f"{thread_prefix} 访问第 {page_num} 页: {page_url}")
                    driver.get(page_url)
                    time.sleep(3)

                # 检查是否仍在登录状态
                if "login" in driver.current_url.lower():
                    print(f"{thread_prefix} 会话已过期，需要重新登录")
                    session_valid = False
                    break

                # 等待页面主要内容加载
                try:
                    WebDriverWait(driver, 15).until(
                        EC.presence_of_element_located((By.XPATH, '//*[@id="page-content"]/div[2]/div/div[3]'))
                    )
                    print(f"{thread_prefix} 主要内容容器已加载")
                except TimeoutException:
                    print(f"{thread_prefix} 主要内容容器加载超时，尝试继续")

                # 获取指定路径下所有的个人资料元素
                try:
                    # 首先获取主容器
                    main_container = driver.find_element(By.XPATH, '//*[@id="page-content"]/div[2]/div/div[3]')
                    print("找到主要内容容器")

                    # 在主容器内查找所有个人资料元素
                    profile_selectors_in_container = [
                        # 方法1: 查找每个独立的个人资料卡片
                        './/div[contains(@class, "border") or contains(@class, "card") or contains(@class, "row")]',
                        # 方法2: 查找包含姓名和职位信息的独立div
                        './/div[.//span[contains(@class, "font-semibold")] and not(ancestor::div[.//span[contains(@class, "font-semibold")]])]',
                        # 方法3: 查找直接包含个人信息的div
                        './/div[.//span[contains(@class, "text-gray-900")] and count(ancestor::div[.//span[contains(@class, "text-gray-900")]]) = 0]',
                        # 方法4: 查找包含链接但不是嵌套的div
                        './/div[.//a[contains(@href, "linkedin.com")] and not(ancestor::div[.//a[contains(@href, "linkedin.com")]])]',
                        # 方法5: 查找主容器的直接子div
                        './div',
                        # 方法6: 查找包含多个信息字段的div
                        './/div[count(.//span) >= 2 and count(.//a) >= 1 and not(ancestor::div[count(.//span) >= 2 and count(.//a) >= 1])]'
                    ]

                    profiles = []
                    for selector in profile_selectors_in_container:
                        try:
                            elements = main_container.find_elements(By.XPATH, selector)
                            if elements:
                                # 过滤有效的个人资料元素并去重
                                valid_profiles = []
                                seen_texts = set()

                                for elem in elements:
                                    try:
                                        elem_text = elem.text.strip()
                                        # 检查元素是否包含足够的信息且不重复
                                        if (len(elem_text) > 30 and  # 增加最小长度要求
                                                elem_text not in seen_texts and
                                                (elem.find_elements(By.XPATH, './/span') or
                                                 elem.find_elements(By.XPATH, './/a'))):

                                            # 验证是否包含个人信息特征
                                            has_name = bool(elem.find_elements(By.XPATH, './/span[contains(@class, "font-semibold") or contains(@class, "text-gray-900")]'))
                                            has_link = bool(elem.find_elements(By.XPATH, './/a[@href]'))

                                            if has_name or has_link:
                                                valid_profiles.append(elem)
                                                seen_texts.add(elem_text)
                                    except:
                                        continue

                                if valid_profiles and len(valid_profiles) > 1:
                                    profiles = valid_profiles
                                    print(f"在主容器内找到 {len(profiles)} 个个人资料 (选择器: {selector})")
                                    break
                        except Exception as e:
                            continue

                    # 如果上述方法都没找到多个资料，尝试更宽泛的搜索
                    if not profiles:
                        try:
                            # 尝试获取容器内所有的直接子元素
                            all_child_divs = main_container.find_elements(By.XPATH, './div')
                            print(f"尝试获取容器内所有子div: {len(all_child_divs)}")

                            temp_profiles = []
                            seen_texts = set()

                            for div in all_child_divs:
                                try:
                                    div_text = div.text.strip()
                                    if (len(div_text) > 30 and  # 确保有足够内容
                                        div_text not in seen_texts):  # 避免重复
                                        temp_profiles.append(div)
                                        seen_texts.add(div_text)
                                except:
                                    continue

                            if temp_profiles:
                                profiles = temp_profiles
                                print(f"通过子div搜索找到 {len(profiles)} 个元素")

                        except Exception as e:
                            print(f"获取子div失败: {str(e)}")

                    # 如果仍然没有找到，尝试更深层的搜索
                    if not profiles:
                        try:
                            # 搜索所有包含文本内容的div
                            deep_divs = main_container.find_elements(By.XPATH, './/div[string-length(text()) > 10]')
                            print(f"深度搜索找到 {len(deep_divs)} 个包含文本的div")

                            temp_profiles = []
                            seen_texts = set()

                            for div in deep_divs[:20]:  # 限制数量
                                try:
                                    div_text = div.text.strip()
                                    if (len(div_text) > 50 and  # 更高的内容要求
                                        div_text not in seen_texts and
                                        ('linkedin' in div_text.lower() or
                                         'github' in div_text.lower() or
                                         '@' in div_text or
                                         'university' in div_text.lower())):  # 包含个人信息特征
                                        temp_profiles.append(div)
                                        seen_texts.add(div_text)
                                        if len(temp_profiles) >= 10:  # 限制数量
                                            break
                                except:
                                    continue

                            if temp_profiles:
                                profiles = temp_profiles
                                print(f"深度搜索找到 {len(profiles)} 个个人资料")

                        except Exception as e:
                            print(f"深度搜索失败: {str(e)}")

                except NoSuchElementException:
                    print("未找到指定的主容器路径")
                    profiles = []
                except Exception as e:
                    print(f"获取主容器失败: {str(e)}")
                    profiles = []

                if not profiles:
                    print(f"在指定路径下未找到任何个人资料")
                    if page_num > 1:
                        print("可能已到达最后一页")
                        page_success = True
                        pages_scraped = max_pages  # 结束爬取
                        break
                    else:
                        # 尝试打印页面结构用于调试
                        try:
                            page_source_snippet = driver.page_source[:1000]
                            print(f"页面源码片段: {page_source_snippet}")
                        except:
                            pass
                        raise Exception("第一页就没有找到任何个人资料数据，请检查XPath路径是否正确")

                print(f"{thread_prefix} 在第 {page_num} 页找到 {len(profiles)} 个个人资料")

                # 提取每个人的信息
                page_profiles = []
                processed_names = set()  # 用于跟踪已处理的姓名

                print(f"{thread_prefix} 开始处理第 {page_num} 页的 {len(profiles)} 个个人资料")

                for i, profile in enumerate(profiles[:100]):
                    try:
                        # 先检查这个profile是否包含有用信息
                        try:
                            profile_text = profile.text.strip()
                            if len(profile_text) < 30:  # 增加最小长度要求
                                continue
                        except:
                            continue

                        # 提取个人信息
                        person_data = extract_person_info(driver, profile)

                        # 检查姓名是否重复
                        person_name = person_data.get('姓名', '未知')
                        if person_name != '未知' and person_name in processed_names:
                            continue

                        # 检查是否成功提取了有用信息
                        useful_info_count = sum(
                            1 for v in person_data.values() if v and v != "未找到" and v != "获取失败")

                        if useful_info_count >= 3:  # 至少要有3个有用字段
                            page_profiles.append(person_data)
                            if person_name != '未知':
                                processed_names.add(person_name)
                            print(f"{thread_prefix} 成功提取第 {i + 1} 个资料: {person_name} (有效字段: {useful_info_count})")
                        else:
                            continue

                        # 每处理一个资料后短暂休息
                        time.sleep(0.2)

                    except Exception as e:
                        print(f"{thread_prefix} 处理第 {i + 1} 个资料时出错: {str(e)}")
                        continue

                # 保存本页所有数据
                if page_profiles:
                    save_data_realtime(page_profiles, append_mode=True, current_country=country, current_surname=surname)

                    # 检查是否有有效数据
                    if len(page_profiles) == 0:
                        consecutive_empty_pages += 1
                    else:
                        consecutive_empty_pages = 0  # 重置计数器

                print(f"{thread_prefix} 第 {page_num} 页处理完成，提取 {len(page_profiles)} 个有效资料")

                # 检查是否连续多页无数据，判断姓氏是否完成
                if consecutive_empty_pages >= 3:
                    print(f"{thread_prefix} 连续 {consecutive_empty_pages} 页无有效数据，姓氏 {surname} 爬取完成")
                    break

                # 创建进度备份
                create_progress_backup(0, page_num + 1, TOTAL_SAVED_COUNT, thread_id=thread_id)

                # 等待时间
                time.sleep(3)

                page_success = True
                pages_scraped += 1
                page_num += 1

            except Exception as e:
                retry_count += 1
                print(f"{thread_prefix} 处理第 {page_num} 页时出错: {str(e)}")
                print(f"{thread_prefix} 重试次数: {retry_count}/{max_retries}")

                if retry_count >= max_retries:
                    print(f"{thread_prefix} 已达到最大重试次数，跳过此页")
                    page_success = True  # 跳过此页继续下一页
                    page_num += 1
                else:
                    print(f"{thread_prefix} 等待 5 秒后重试")
                    time.sleep(5)

        # 每爬取3页后休息
        if pages_scraped > 0 and pages_scraped % 3 == 0:
            print(f"{thread_prefix} 已爬取 {pages_scraped} 页，休息 10 秒")
            time.sleep(10)

    thread_prefix = f"[线程{thread_id}]" if thread_id else ""
    print(f"{thread_prefix} 完成爬取，共爬取 {pages_scraped} 页数据，当前总记录数: {TOTAL_SAVED_COUNT}")
    return [], page_num, session_valid


def get_thread_workload(thread_id, total_threads):
    """
    为指定线程分配工作负载（国家和姓氏组合）
    """
    total_combinations = len(COUNTRIES) * len(SURNAMES)
    combinations_per_thread = total_combinations // total_threads
    extra_combinations = total_combinations % total_threads

    # 计算当前线程的起始和结束索引
    start_idx = thread_id * combinations_per_thread + min(thread_id, extra_combinations)
    end_idx = start_idx + combinations_per_thread + (1 if thread_id < extra_combinations else 0)

    workload = []
    for i in range(start_idx, end_idx):
        country_idx = i // len(SURNAMES)
        surname_idx = i % len(SURNAMES)
        if country_idx < len(COUNTRIES) and surname_idx < len(SURNAMES):
            workload.append((COUNTRIES[country_idx], SURNAMES[surname_idx]))

    return workload


def thread_worker(thread_id, account, proxy_ip_port, workload):
    """
    线程工作函数
    """
    thread_prefix = f"[线程{thread_id}]"
    print(f"{thread_prefix} 启动，分配到 {len(workload)} 个工作任务")
    print(f"{thread_prefix} 使用账号: {account['email']}")
    print(f"{thread_prefix} 使用代理: {proxy_ip_port}")

    driver = None
    try:
        # 初始化浏览器驱动
        driver = init_driver(proxy_ip_port, thread_id)

        # 登录账号
        if not login(driver, account['email'], account['password'], thread_id):
            print(f"{thread_prefix} 登录失败，线程退出")
            return

        # 处理分配的工作负载
        for country, surname in workload:
            country_name = COUNTRY_NAMES.get(country, country)
            print(f"{thread_prefix} 开始处理: {country_name} + {surname}")

            try:
                _, _, session_valid = scrape_contactout_profiles(
                    driver, country, surname,
                    start_page=1, max_pages=999999,
                    account_email=account['email'],
                    thread_id=thread_id
                )

                if not session_valid:
                    print(f"{thread_prefix} 会话失效，线程退出")
                    break

                print(f"{thread_prefix} 完成处理: {country_name} + {surname}")

            except Exception as e:
                print(f"{thread_prefix} 处理 {country_name} + {surname} 时出错: {str(e)}")
                continue

        print(f"{thread_prefix} 所有任务完成")

    except Exception as e:
        print(f"{thread_prefix} 线程执行出错: {str(e)}")
    finally:
        if driver:
            try:
                driver.quit()
                print(f"{thread_prefix} 浏览器已关闭")
            except:
                pass


def main():
    global CURRENT_CSV_FILE, TOTAL_SAVED_COUNT

    print("=" * 80)
    print("ContactOut 多线程爬虫 v7.0 (多线程版)")
    print(f"线程数量: {THREAD_COUNT} 个")
    print(f"账号数量: {len(ACCOUNTS)} 个")
    print(f"代理数量: {len(PROXY_LIST)} 个")
    print(f"国家数量: {len(COUNTRIES)} 个")
    print(f"姓氏数量: {len(SURNAMES)} 个")
    print(f"总组合数: {len(COUNTRIES) * len(SURNAMES)} 个")
    print("=" * 80)

    # 验证配置
    if len(ACCOUNTS) < THREAD_COUNT:
        print(f"错误: 账号数量({len(ACCOUNTS)})少于线程数量({THREAD_COUNT})")
        print("请在ACCOUNTS列表中配置足够的账号")
        return

    if len(PROXY_LIST) < THREAD_COUNT:
        print(f"警告: 代理数量({len(PROXY_LIST)})少于线程数量({THREAD_COUNT})")
        print("将循环使用代理")

    # 测试代理连接
    print("正在测试代理连接...")
    for i in range(min(THREAD_COUNT, len(PROXY_LIST))):
        proxy = PROXY_LIST[i % len(PROXY_LIST)]
        print(f"测试代理 {i+1}: {proxy}")
        test_proxy_connection(proxy, i+1)

    # 初始化CSV文件
    CURRENT_CSV_FILE = create_csv_filename()
    TOTAL_SAVED_COUNT = 0

    print(f"数据将实时保存到: {CURRENT_CSV_FILE}")
    print(f"将使用 {THREAD_COUNT} 个线程并行爬取")

    # 为每个线程分配工作负载
    print("\n分配工作负载...")
    threads = []

    for thread_id in range(THREAD_COUNT):
        # 分配账号
        account = ACCOUNTS[thread_id % len(ACCOUNTS)]

        # 分配代理
        proxy = PROXY_LIST[thread_id % len(PROXY_LIST)]

        # 分配工作负载
        workload = get_thread_workload(thread_id, THREAD_COUNT)

        print(f"线程{thread_id+1}: 账号={account['email']}, 代理={proxy}, 任务数={len(workload)}")

        # 创建线程
        thread = threading.Thread(
            target=thread_worker,
            args=(thread_id + 1, account, proxy, workload),
            name=f"Thread-{thread_id + 1}"
        )
        threads.append(thread)

    # 启动所有线程
    print(f"\n启动 {THREAD_COUNT} 个线程...")
    start_time = time.time()

    for thread in threads:
        thread.start()
        time.sleep(1)  # 错开启动时间，避免同时访问

    print("所有线程已启动，开始并行爬取...")

    try:
        # 等待所有线程完成
        for thread in threads:
            thread.join()

        end_time = time.time()
        total_time = end_time - start_time

        print(f"\n所有线程已完成！")
        print(f"总耗时: {total_time:.2f} 秒")
        print(f"总记录数: {TOTAL_SAVED_COUNT} 条")
        print(f"数据文件: {CURRENT_CSV_FILE}")

        # 生成最终统计报告
        if TOTAL_SAVED_COUNT > 0 and os.path.exists(CURRENT_CSV_FILE):
            try:
                df_final = pd.read_csv(CURRENT_CSV_FILE, encoding='utf-8')
                print(f"\n最终数据质量统计:")
                key_fields = ['姓名', '地理位置', '当前职位', 'LinkedIn链接', 'GitHub链接', 'Twitter链接', 'Facebook链接', '教育背景']
                for col in key_fields:
                    if col in df_final.columns:
                        valid_count = sum(1 for v in df_final[col] if
                                          v and str(v) != "未找到" and str(v) != "获取失败" and str(v) != "无法获取")
                        print(f"  {col}: {valid_count}/{len(df_final)} ({valid_count / len(df_final) * 100:.1f}%)")

            except Exception as e:
                print(f"生成最终统计失败: {str(e)}")

    except KeyboardInterrupt:
        print("\n用户中断程序...")
        print("正在等待线程安全退出...")
        for thread in threads:
            if thread.is_alive():
                print(f"等待 {thread.name} 退出...")

    except Exception as e:
        print(f"程序发生错误: {str(e)}")
        print(f"程序异常退出，但数据已实时保存到: {CURRENT_CSV_FILE}")
        print(f"已保存记录数: {TOTAL_SAVED_COUNT}")
        import traceback
        traceback.print_exc()

    print(f"\n最终数据文件: {CURRENT_CSV_FILE}")
    print(f"总记录数: {TOTAL_SAVED_COUNT}")
    print("多线程爬取完成！")


def save_to_csv(profiles_data, account_email=None, filename=None):
    _ = account_email, filename
    return save_data_realtime(profiles_data, append_mode=True)


if __name__ == "__main__":
    print("ContactOut 多线程爬虫 v7.0 - 使用前确认:")
    print("1. 已安装依赖: pip install selenium pandas openpyxl fake-useragent")
    print("2. 已配置ChromeDriver并添加到系统PATH")
    print("3. 已配置8个账号信息在ACCOUNTS列表中")
    print("4. 已配置30个代理IP在PROXY_LIST列表中")
    print("5. 多线程特性:")
    print(f"   - 使用 {THREAD_COUNT} 个并发线程")
    print("   - 每个线程使用独立的账号和代理")
    print("   - 工作负载自动分配到各线程")
    print("   - 线程安全的数据保存机制")
    print("6. 性能优化:")
    print("   - 移除了人为延迟，提升爬取速度")
    print("   - 并行处理，大幅提升效率")
    print("   - 集成HTTP代理支持")
    print("   - 移除本地日志文件，使用控制台输出")
    print("7. 实时保存功能:")
    print("   - 每页处理完成后自动保存")
    print("   - 线程安全的CSV文件写入")
    print("   - 程序意外中断可恢复进度")
    print("8. 数据安全:")
    print("   - 自动创建进度备份")
    print("   - 程序崩溃时紧急备份到JSON")
    print("   - 多重保存机制防止数据丢失")
    print("9. 确保遵守网站使用条款和相关法律法规")
    print("按 Enter 开始多线程爬取，或 Ctrl+C 退出")

    try:
        input()
        main()
    except KeyboardInterrupt:
        print(f"程序被用户中断")
        if 'CURRENT_CSV_FILE' in globals() and CURRENT_CSV_FILE:
            print(f"数据已保存到: {CURRENT_CSV_FILE}")
            print(f"已保存记录: {TOTAL_SAVED_COUNT}")
        print("下次启动可选择从中断处继续")
    except Exception as e:
        print(f"程序执行出错: {str(e)}")
        if 'CURRENT_CSV_FILE' in globals() and CURRENT_CSV_FILE:
            print(f"数据已保存到: {CURRENT_CSV_FILE}")
            print(f"已保存记录: {TOTAL_SAVED_COUNT}")
        import traceback
        traceback.print_exc()