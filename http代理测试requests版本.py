#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import requests
import random
import time
#测试python版本为：python3.9.5，低于3.9版本会报错
#如果提示requests出错，可能需要安装request 运行 pip install requests
def get_proxy(headers):
    #proxy_url可通过网站购买后生成代理api链接，每次请求api链接都是新的ip
    proxy_url = 'http://diy.qydailiip.com/api/ip/api?order=202507151605129288&num=30&sep=\n&anonymity=&model=&protocol=https&isp=&kill_address=&kill_port=&address=&port=&type=txt&apikey=017eaae12972e320bae7e162e24486c0'
    aaa=requests.get(proxy_url, headers=headers).text
    proxy_host = aaa.splitlines()[0]
    print('代理IP为：'+proxy_host)
    #proxy_host='117.35.254.105:22001'
    #proxy_host='192.168.0.134:1080'
    proxy = {
        'http': 'http://'+proxy_host,
        'https': 'http://'+proxy_host
    }
    return proxy


if __name__ == '__main__':

    
    headers = {
        "User-Agent": 'Mozilla/5.0'
    }
    
    for i in range(3):
        proxy = get_proxy(headers)
        print('HTTPS测试')
        requests.packages.urllib3.disable_warnings()#关闭HTTPS校验
        url = 'https://www.jianshu.com/'
        #url = 'http://myip.top/'
        try:
            r = requests.get(url, headers=headers, proxies=proxy, verify=False)
            print(r.status_code)
            print(r.text)
        except Exception as e:
            print(e)


        url = 'https://myip.top'
        try:
            r = requests.get(url, headers=headers, proxies=proxy, verify=False)
            print(r.status_code)
            print(r.text)
        except:
            print('代理使用失败，请更换代理IP')
        time.sleep(1)

