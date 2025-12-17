#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
股票数据获取演示程序
展示如何使用股票数据获取工具获取日线和分时数据
"""

import akshare as ak
import pandas as pd
from datetime import datetime
import os


def get_daily_stock_data(symbol, adjust=""):
    """
    获取股票历史日线数据
    
    Parameters:
    symbol: 股票代码，如 '000001' 或 '600000'
    adjust: 复权选择，默认为 "" (不复权)，可选 "qfq" (前复权), "hfq" (后复权)
    
    Returns:
    DataFrame: 包含股票历史日线数据
    """
    try:
        print(f"正在获取股票 {symbol} 的历史日线数据...")
        
        # 使用akshare获取股票历史数据
        stock_hist = ak.stock_zh_a_hist(
            symbol=symbol,
            period="daily",
            start_date="19900101",  # 从最早的日期开始
            end_date=datetime.now().strftime("%Y%m%d"),  # 到今天的日期
            adjust=adjust
        )
        
        if stock_hist.empty:
            print(f"未能获取到股票 {symbol} 的日线数据，请检查股票代码是否正确")
            return None
            
        print(f"成功获取到 {len(stock_hist)} 条日线记录")
        
        # 添加股票代码列
        stock_hist['股票代码'] = symbol
        
        return stock_hist
        
    except Exception as e:
        print(f"获取股票日线数据时出错: {e}")
        return None


def get_minutely_stock_data(symbol, period="5", date=None):
    """
    获取股票分时数据（分钟级别）
    
    Parameters:
    symbol: 股票代码，如 '000001' 或 '600000'
    period: 分时周期，默认为 "5" (5分钟线)，可选 "1", "5", "15", "30", "60"
    date: 指定日期，格式为 "YYYY-MM-DD"，默认为最近交易日
    
    Returns:
    DataFrame: 包含股票分时数据
    """
    try:
        print(f"正在获取股票 {symbol} 的{period}分钟线数据...")
        
        # 如果未指定日期，则获取最近的数据
        if date is None:
            # 使用默认的起始和结束日期以获取最近的分时数据
            data = ak.stock_zh_a_hist_min_em(symbol=symbol, period=period, 
                                             adjust='')
        else:
            # 使用指定日期范围
            start_date = f"{date} 09:30:00"
            end_date = f"{date} 15:00:00"
            data = ak.stock_zh_a_hist_min_em(symbol=symbol, period=period, 
                                             adjust='', start_date=start_date, 
                                             end_date=end_date)
        
        if data is None or data.empty:
            print(f"未能获取到股票 {symbol} 的分时数据，请检查股票代码和日期是否正确")
            return None
            
        print(f"成功获取到 {len(data)} 条{period}分钟线记录")
        
        # 添加股票代码列
        data['股票代码'] = symbol
        
        return data
    except Exception as e:
        print(f"获取股票分时数据失败: {e}")
        return None


def save_to_csv(data, filename):
    """
    将数据保存为CSV文件
    """
    try:
        data.to_csv(filename, index=False, encoding='utf-8-sig')
        print(f"数据已成功保存到 {filename}")
        return filename
    except Exception as e:
        print(f"保存CSV文件失败: {e}")
        return None


def demo():
    print("=" * 60)
    print("股票数据获取演示（支持日线和分时数据）")
    print("=" * 60)
    
    # 示例1：获取平安银行(000001)日线数据
    print("\n示例1：获取平安银行(000001)不复权历史日线数据")
    data1 = get_daily_stock_data("000001", adjust="")
    if data1 is not None and not data1.empty:
        print(f"获取到 {len(data1)} 条数据")
        print("前5行数据预览：")
        print(data1.head())
        
        # 保存为CSV
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        save_to_csv(data1, f"demo_daily_pabank_unadjusted_{timestamp}.csv")
    else:
        print("获取日线数据失败")
    
    # 示例2：获取浦发银行(600000)前复权数据
    print("\n示例2：获取浦发银行(600000)前复权历史日线数据")
    data2 = get_daily_stock_data("600000", adjust="qfq")
    if data2 is not None and not data2.empty:
        print(f"获取到 {len(data2)} 条数据")
        print("前5行数据预览：")
        print(data2.head())
        
        # 保存为CSV
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        save_to_csv(data2, f"demo_daily_spdb_qfq_{timestamp}.csv")
    else:
        print("获取日线数据失败")
    
    # 示例3：获取分时数据
    print("\n示例3：获取平安银行(000001)5分钟线分时数据（最近）")
    data3 = get_minutely_stock_data("000001", period="5")
    if data3 is not None and not data3.empty:
        print(f"获取到 {len(data3)} 条数据")
        print("前5行数据预览：")
        print(data3.head())
        
        # 保存为CSV
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        save_to_csv(data3, f"demo_minutely_pabank_5min_{timestamp}.csv")
    else:
        print("获取分时数据失败")


def interactive_mode():
    """交互式模式"""
    while True:
        print("\n" + "=" * 60)
        print("股票数据获取工具 - 交互模式")
        print("=" * 60)
        print("功能选项：")
        print("1. 获取股票历史日线数据")
        print("2. 获取股票分时数据（分钟线）")
        print("3. 退出程序")
        
        choice = input("\n请选择功能 (1-3): ").strip()
        
        if choice == "1":
            symbol = input("请输入股票代码（例如：000001 或 600000）: ").strip()
            
            print("请选择复权方式:")
            print("1. 不复权")
            print("2. 前复权")
            print("3. 后复权")
            adj_choice = input("请输入选择 (1/2/3，默认为1): ").strip()
            
            adjust_map = {"1": "", "2": "qfq", "3": "hfq"}
            adjust = adjust_map.get(adj_choice, "")
            
            print(f"\n正在获取股票 {symbol} 的历史日线数据...")
            data = get_daily_stock_data(symbol, adjust)
            
            if data is not None and not data.empty:
                print(f"成功获取到 {len(data)} 条数据")
                
                # 显示数据预览
                preview_rows = min(10, len(data))
                print(f"\n前{preview_rows}行数据预览：")
                print(data.head(preview_rows))
                
                # 询问是否保存
                save_choice = input(f"\n是否保存数据到CSV文件? (y/n，默认为y): ").strip().lower()
                if save_choice in ['', 'y', 'yes']:
                    adjust_name = {"": "不复权", "qfq": "前复权", "hfq": "后复权"}[adjust]
                    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                    filename = f"stock_daily_{symbol}_{adjust_name}_{timestamp}.csv"
                    
                    save_to_csv(data, filename)
                    
                    # 询问是否查看数据统计
                    stats_choice = input("是否查看数据统计信息? (y/n，默认为n): ").strip().lower()
                    if stats_choice in ['y', 'yes']:
                        print("\n数据统计信息：")
                        print(f"数据时间范围: {data['日期'].min()} 到 {data['日期'].max()}")
                        print(f"总交易日数: {len(data)}")
                        print(f"最高价: {data['最高'].max()}")
                        print(f"最低价: {data['最低'].min()}")
                        print(f"平均成交量: {data['成交量'].mean():,.0f}")
            else:
                print("未能获取到数据，请检查股票代码是否正确")
        
        elif choice == "2":
            symbol = input("请输入股票代码（例如：000001 或 600000）: ").strip()
            
            print("请选择分时周期:")
            print("1. 1分钟线")
            print("2. 5分钟线")
            print("3. 15分钟线")
            print("4. 30分钟线")
            print("5. 60分钟线")
            period_choice = input("请输入选择 (1/2/3/4/5，默认为2): ").strip()
            
            period_map = {"1": "1", "2": "5", "3": "15", "4": "30", "5": "60"}
            period = period_map.get(period_choice, "5")
            
            date_input = input("请输入日期 (格式：YYYY-MM-DD，留空则获取最近数据): ").strip()
            if date_input == "":
                date_input = None
            
            print(f"\n正在获取股票 {symbol} 的{period}分钟线数据...")
            data = get_minutely_stock_data(symbol, period=period, date=date_input)
            
            if data is not None and not data.empty:
                print(f"成功获取到 {len(data)} 条数据")
                
                # 显示数据预览
                preview_rows = min(10, len(data))
                print(f"\n前{preview_rows}行数据预览：")
                print(data.head(preview_rows))
                
                # 询问是否保存
                save_choice = input(f"\n是否保存数据到CSV文件? (y/n，默认为y): ").strip().lower()
                if save_choice in ['', 'y', 'yes']:
                    date_str = date_input if date_input else "recent"
                    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                    filename = f"stock_minutely_{symbol}_{period}min_{date_str}_{timestamp}.csv"
                    
                    save_to_csv(data, filename)
                    
                    # 询问是否查看数据统计
                    stats_choice = input("是否查看数据统计信息? (y/n，默认为n): ").strip().lower()
                    if stats_choice in ['y', 'yes']:
                        print("\n数据统计信息：")
                        if '时间' in data.columns:
                            print(f"数据时间范围: {data['时间'].min()} 到 {data['时间'].max()}")
                        print(f"总数据点数: {len(data)}")
                        if '最高' in data.columns:
                            print(f"最高价: {data['最高'].max()}")
                        if '最低' in data.columns:
                            print(f"最低价: {data['最低'].min()}")
                        if '成交量' in data.columns:
                            print(f"平均成交量: {data['成交量'].mean():,.0f}")
            else:
                print("未能获取到数据，请检查股票代码是否正确或日期是否为交易日")
        
        elif choice == "3":
            print("感谢使用股票数据获取工具！")
            break
        
        else:
            print("无效选择，请重新输入")


if __name__ == "__main__":
    print("请选择运行模式：")
    print("1. 演示模式")
    print("2. 交互模式")
    
    mode = input("请输入选择 (1/2): ").strip()
    
    if mode == "1":
        demo()
    elif mode == "2":
        interactive_mode()
    else:
        print("无效选择，启动交互模式")
        interactive_mode()