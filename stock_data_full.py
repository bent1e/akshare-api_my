#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
股票数据获取工具（支持日线和分时数据）
输入股票代码，获取该股票的历史日线数据或分时数据，并保存为CSV文件
"""

import akshare as ak
import pandas as pd
import argparse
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


def main():
    parser = argparse.ArgumentParser(description='获取股票数据并保存为CSV（支持日线和分时数据）')
    parser.add_argument('symbol', help='股票代码，例如：000001 或 600000')
    parser.add_argument('--data-type', choices=['daily', 'minutely'], default='daily',
                        help='数据类型：daily(日线数据)、minutely(分时数据)')
    parser.add_argument('--adjust', choices=['', 'qfq', 'hfq'], default='', 
                        help='复权选择：空(不复权)、qfq(前复权)、hfq(后复权) - 仅用于日线数据')
    parser.add_argument('--period', choices=['1', '5', '15', '30', '60'], default='5',
                        help='分时周期：1/5/15/30/60分钟 - 仅用于分时数据')
    parser.add_argument('--date', help='指定日期(YYYY-MM-DD) - 仅用于分时数据')
    parser.add_argument('--output', '-o', help='输出文件名')
    
    args = parser.parse_args()
    
    # 根据数据类型获取数据
    if args.data_type == "daily":
        data = get_daily_stock_data(args.symbol, args.adjust)
        
        if args.output:
            output_file = args.output
        else:
            adjust_name = {"": "不复权", "qfq": "前复权", "hfq": "后复权"}[args.adjust]
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            output_file = f"stock_daily_{args.symbol}_{adjust_name}_{timestamp}.csv"
    else:
        data = get_minutely_stock_data(args.symbol, args.period, args.date)
        
        if args.output:
            output_file = args.output
        else:
            date_str = args.date if args.date else "recent"
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            output_file = f"stock_minutely_{args.symbol}_{args.period}min_{date_str}_{timestamp}.csv"
    
    if data is not None and not data.empty:
        save_to_csv(data, output_file)
        print(f"共获取到 {len(data)} 条数据")
    else:
        print("未能获取到数据，请检查股票代码是否正确")


def interactive_mode():
    """交互式模式"""
    print("=" * 60)
    print("股票数据获取工具 - 交互模式")
    print("=" * 60)
    
    symbol = input("请输入股票代码（例如：000001 或 600000）: ").strip()
    
    print("请选择数据类型:")
    print("1. 日线数据")
    print("2. 分时数据")
    data_type_choice = input("请输入选择 (1/2，默认为1): ").strip()
    
    if data_type_choice == "2":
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
        
        data = get_minutely_stock_data(symbol, period=period, date=date_input)
        
        if data is not None and not data.empty:
            date_str = date_input if date_input else "recent"
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            output_file = f"stock_minutely_{symbol}_{period}min_{date_str}_{timestamp}.csv"
            
            save_to_csv(data, output_file)
            print(f"共获取到 {len(data)} 条数据")
        else:
            print("未能获取到数据，请检查股票代码是否正确")
    else:
        print("请选择复权方式:")
        print("1. 不复权")
        print("2. 前复权")
        print("3. 后复权")
        choice = input("请输入选择 (1/2/3，默认为1): ").strip()
        
        adjust_map = {"1": "", "2": "qfq", "3": "hfq"}
        adjust = adjust_map.get(choice, "")
        
        data = get_daily_stock_data(symbol, adjust)
        
        if data is not None and not data.empty:
            adjust_name = {"": "不复权", "qfq": "前复权", "hfq": "后复权"}[adjust]
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            output_file = f"stock_daily_{symbol}_{adjust_name}_{timestamp}.csv"
            
            save_to_csv(data, output_file)
            print(f"共获取到 {len(data)} 条数据")
        else:
            print("未能获取到数据，请检查股票代码是否正确")


if __name__ == "__main__":
    import sys
    if len(sys.argv) == 1:
        interactive_mode()
    else:
        main()