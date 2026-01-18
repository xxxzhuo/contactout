#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
快速测试多线程配置
"""

# 直接导入配置
from contactout import THREAD_COUNT, ACCOUNTS, PROXY_LIST, get_thread_workload

def main():
    print("=" * 60)
    print("ContactOut 多线程配置快速测试")
    print("=" * 60)
    
    print(f"线程数量: {THREAD_COUNT}")
    print(f"账号数量: {len(ACCOUNTS)}")
    print(f"代理数量: {len(PROXY_LIST)}")
    
    print("\n账号配置:")
    for i, account in enumerate(ACCOUNTS):
        print(f"  账号{i+1}: {account['email']}")
    
    print("\n代理配置 (前8个):")
    for i, proxy in enumerate(PROXY_LIST[:8]):
        print(f"  代理{i+1}: {proxy}")
    
    print("\n线程分配:")
    for thread_id in range(THREAD_COUNT):
        account = ACCOUNTS[thread_id % len(ACCOUNTS)]
        proxy = PROXY_LIST[thread_id % len(PROXY_LIST)]
        workload = get_thread_workload(thread_id, THREAD_COUNT)
        
        print(f"线程{thread_id+1}:")
        print(f"  账号: {account['email']}")
        print(f"  代理: {proxy}")
        print(f"  任务: {len(workload)} 个")
    
    print("\n配置验证:")
    if len(ACCOUNTS) >= THREAD_COUNT:
        print("✅ 账号配置充足")
    else:
        print("❌ 账号配置不足")
    
    if len(PROXY_LIST) >= THREAD_COUNT:
        print("✅ 代理配置充足")
    else:
        print("⚠️  代理配置不足，将循环使用")
    
    print("=" * 60)

if __name__ == "__main__":
    main()
