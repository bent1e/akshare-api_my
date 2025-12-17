#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
简化版股票历史数据导出工具
输入股票代码，获取该股票的所有历史日线数据，并保存为CSV文件
"""

import akshare as ak
import pandas as pd
import argparse
from datetime import datetime
import os


def export_stock_history_to_csv(symbol, adjust="", output_dir="./"):
    """
    获取股票历史数据并保存为CSV文件
    
    Parameters:
    symbol: 股票代码，如 '000001' 或 '600000'
    adjust: 复权选择，''表示不复权，'qfq'表示前复权，'hfq'表示后复权
    output_dir: 输出目录，默认为当前目录
    
    Returns:
    str: 保存的文件路径，如果失败则返回None
    """
    try:
        print(f"正在获取股票 {symbol} 的历史数据...")
        
        # 根据股票代码判断市场（如果是6位数字）
        if len(symbol) == 6:
            if symbol.startswith(('000', '001', '002', '300', '301', '688')):
                market_symbol = f"sz{symbol}"
            else:
                market_symbol = f"sh{symbol}"
        else:
            market_symbol = symbol
        
        # 使用akshare获取股票历史数据
        stock_hist = ak.stock_zh_a_hist(
            symbol=symbol,  # 直接使用股票代码，不需要加市场前缀
            period="daily",
            start_date="19900101",  # 从最早的日期开始
            end_date=datetime.now().strftime("%Y%m%d"),  # 到今天的日期
            adjust=adjust
        )
        
        if stock_hist.empty:
            print(f"未能获取到股票 {symbol} 的数据，请检查股票代码是否正确")
            return None
            
        print(f"成功获取到 {len(stock_hist)} 条记录")
        
        # 创建输出目录（如果不存在）
        os.makedirs(output_dir, exist_ok=True)
        
        # 确定输出文件名
        adjust_name = {"": "不复权", "qfq": "前复权", "hfq": "后复权"}[adjust]
        filename = f"{symbol}_历史数据_{adjust_name}.csv"
        filepath = os.path.join(output_dir, filename)
        
        # 保存为CSV
        stock_hist.to_csv(filepath, index=False, encoding='utf-8-sig')
        print(f"数据已保存到 {filepath}")
        
        return filepath
        
    except Exception as e:
        print(f"获取或保存股票数据时出错: {e}")
        return None


def main():
    parser = argparse.ArgumentParser(description='获取股票历史数据并保存为CSV文件')
    parser.add_argument('symbol', help='股票代码，例如: 000001, 600000')
    parser.add_argument('--adjust', choices=['', 'qfq', 'hfq'], default='', 
                        help='复权方式: 空(不复权), qfq(前复权), hfq(后复权)')
    parser.add_argument('--output-dir', default='./', help='输出目录，默认为当前目录')
    
    args = parser.parse_args()
    
    # 导出股票数据
    filepath = export_stock_history_to_csv(args.symbol, args.adjust, args.output_dir)
    
    if filepath:
        print(f"\n处理完成！数据已保存至 {filepath}")
    else:
        print("处理失败，请检查股票代码是否正确")


def simple_export(symbol, adjust=""):
    """
    简单导出函数，可以直接在代码中调用
    
    Parameters:
    symbol: 股票代码
    adjust: 复权方式 ('', 'qfq', 'hfq')
    
    Returns:
    str: 保存的文件路径
    """
    return export_stock_history_to_csv(symbol, adjust)


if __name__ == "__main__":
    # 如果没有命令行参数，显示帮助信息并提供交互式输入
    import sys
    if len(sys.argv) == 1:
        print("=" * 60)
        print("股票历史数据导出工具")
        print("=" * 60)
        print("使用方法:")
        print("1. 命令行方式: python simple_stock_csv_exporter.py 000001")
        print("2. 命令行方式: python simple_stock_csv_exporter.py 600000 --adjust qfq")
        print()
        
        # 交互式输入
        symbol = input("请输入股票代码 (例如: 000001, 600000): ").strip()
        if not symbol:
            print("股票代码不能为空！")
            exit(1)
            
        print("\n请选择复权方式:")
        print("1. 不复权")
        print("2. 前复权")
        print("3. 后复权")
        
        choice = input("请输入选择 (1/2/3, 默认为1): ").strip()
        adjust_map = {"1": "", "2": "qfq", "3": "hfq", "": ""}
        adjust = adjust_map.get(choice, "")
        
        filepath = export_stock_history_to_csv(symbol, adjust)
        
        if filepath:
            print(f"\n处理完成！数据已保存至 {filepath}")
        else:
            print("处理失败，请检查股票代码是否正确")
    else:
        # 使用命令行参数
        main()