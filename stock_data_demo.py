#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
股票历史数据获取Demo
输入股票代码，获取该股票的所有历史日线数据，并保存为CSV文件
"""

import akshare as ak
import pandas as pd
import sys
import os
from datetime import datetime


def get_stock_history_data(symbol, adjust=""):
    """
    获取股票历史数据
    
    Parameters:
    symbol: 股票代码，如 '000001' 或 'sh600000'
    adjust: 复权选择，''表示不复权，'qfq'表示前复权，'hfq'表示后复权
    
    Returns:
    DataFrame: 包含股票历史数据的DataFrame
    """
    try:
        # 如果股票代码长度为6位，则默认认为是沪深A股，添加市场前缀
        if len(symbol) == 6:
            if symbol.startswith(('000', '001', '002', '300', '301', '688')):
                symbol = f"sz{symbol}"  # 深圳股票
            else:
                symbol = f"sh{symbol}"  # 上海股票
        
        print(f"正在获取股票 {symbol} 的历史数据...")
        
        # 使用akshare获取股票历史数据
        # 这里我们获取最大范围的数据（从很早的时间到当前）
        stock_hist = ak.stock_zh_a_hist(
            symbol=symbol.replace("sh", "").replace("sz", ""),  # 移除市场前缀，因为这个接口不需要
            period="daily",
            start_date="19900101",  # 从最早的日期开始
            end_date=datetime.now().strftime("%Y%m%d"),  # 到今天的日期
            adjust=adjust
        )
        
        if stock_hist.empty:
            print(f"未能获取到股票 {symbol} 的数据，请检查股票代码是否正确")
            return None
            
        print(f"成功获取到 {len(stock_hist)} 条记录")
        return stock_hist
        
    except Exception as e:
        print(f"获取股票数据时出错: {e}")
        return None


def save_to_csv(df, filename):
    """
    将DataFrame保存为CSV文件
    
    Parameters:
    df: 要保存的DataFrame
    filename: 文件名
    """
    try:
        df.to_csv(filename, index=False, encoding='utf-8-sig')
        print(f"数据已保存到 {filename}")
    except Exception as e:
        print(f"保存文件时出错: {e}")


def main():
    print("=" * 50)
    print("股票历史数据获取工具")
    print("=" * 50)
    
    # 获取用户输入
    symbol = input("请输入股票代码 (例如: 000001, 600000): ").strip()
    
    if not symbol:
        print("股票代码不能为空！")
        return
    
    # 获取复权选项
    print("\n请选择复权方式:")
    print("1. 不复权 (默认)")
    print("2. 前复权")
    print("3. 后复权")
    
    adjust_choice = input("请输入选择 (1/2/3, 默认为1): ").strip()
    
    adjust_map = {"1": "", "2": "qfq", "3": "hfq"}
    adjust = adjust_map.get(adjust_choice, "")
    
    # 获取股票历史数据
    stock_data = get_stock_history_data(symbol, adjust)
    
    if stock_data is not None and not stock_data.empty:
        # 显示数据预览
        print("\n数据预览:")
        print(stock_data.head())
        print(f"\n数据形状: {stock_data.shape}")
        
        # 确定输出文件名
        adjust_name = {"": "不复权", "qfq": "前复权", "hfq": "后复权"}[adjust]
        filename = f"{symbol}_历史数据_{adjust_name}.csv"
        
        # 保存为CSV
        save_to_csv(stock_data, filename)
        
        print(f"\n处理完成！数据已保存至 {filename}")
    else:
        print("获取数据失败，请检查股票代码是否正确")


def demo_example():
    """演示函数，展示如何直接调用"""
    print("演示模式：获取平安银行(000001)的历史数据")
    
    # 获取不复权数据
    stock_data = get_stock_history_data("000001", "")
    
    if stock_data is not None and not stock_data.empty:
        print("\n平安银行历史数据预览:")
        print(stock_data.head(10))
        print(f"\n总共 {len(stock_data)} 条记录")
        
        # 保存为CSV
        save_to_csv(stock_data, "000001_pingan_bank_unadjusted.csv")
        
        # 获取前复权数据
        print("\n获取前复权数据...")
        stock_data_qfq = get_stock_history_data("000001", "qfq")
        if stock_data_qfq is not None and not stock_data_qfq.empty:
            save_to_csv(stock_data_qfq, "000001_pingan_bank_qfq.csv")


if __name__ == "__main__":
    print("选择运行模式:")
    print("1. 交互模式 (手动输入股票代码)")
    print("2. 演示模式 (获取平安银行数据)")
    
    mode = input("请选择模式 (1/2): ").strip()
    
    if mode == "2":
        demo_example()
    else:
        main()