import gradio as gr
import pandas as pd
import akshare as ak
from datetime import datetime
import os

def get_stock_data(symbol, data_type, adjust, period=None, date=None):
    """
    获取股票数据
    
    Args:
        symbol: 股票代码
        data_type: 数据类型 ('daily', 'minutely')
        adjust: 复权方式 ('未复权', '前复权', '后复权')
        period: 分时数据周期 (1, 5, 15, 30, 60)
        date: 指定日期 (用于分时数据)
    
    Returns:
        DataFrame: 股票数据
    """
    try:
        # 确保股票代码格式正确
        if len(symbol) == 6:
            if symbol.startswith('6'):
                symbol = f"{symbol}.SH"  # 上海证券交易所
            elif symbol.startswith(('0', '3')):
                symbol = f"{symbol}.SZ"  # 深圳证券交易所
        
        if data_type == 'daily':
            # 映射复权参数
            adjust_map = {
                '未复权': '',
                '前复权': 'qfq',
                '后复权': 'hfq'
            }
            
            df = ak.stock_zh_a_hist(
                symbol=symbol.replace('.SH', '').replace('.SZ', ''),
                period="daily",
                adjust=adjust_map[adjust],
                start_date="",
                end_date="",
                market_type=None
            )
            
            # 重命名列以匹配标准格式
            column_mapping = {
                '日期': 'date',
                '开盘': 'open',
                '收盘': 'close', 
                '最高': 'high',
                '最低': 'low',
                '成交量': 'volume',
                '成交额': 'amount',
                '振幅': 'amplitude',
                '涨跌幅': 'pct_change',
                '涨跌额': 'change',
                '换手率': 'turnover_rate'
            }
            df.rename(columns=column_mapping, inplace=True)
            
        elif data_type == 'minutely':
            if period is None:
                period = 5  # 默认5分钟
            
            df = ak.stock_zh_a_hist_min_em(
                symbol=symbol.replace('.SH', '').replace('.SZ', ''),
                period=period,
                adjust='',
                start_date=date if date else "",
                end_date=date if date else ""
            )
            
            # 重命名列
            column_mapping = {
                '时间': 'datetime',
                '开盘': 'open',
                '收盘': 'close',
                '最高': 'high', 
                '最低': 'low',
                '成交量': 'volume',
                '成交额': 'amount',
                '振幅': 'amplitude',
                '涨跌幅': 'pct_change',
                '涨跌额': 'change',
                '换手率': 'turnover_rate'
            }
            df.rename(columns=column_mapping, inplace=True)
        
        return df
    
    except Exception as e:
        raise gr.Error(f"获取数据时发生错误: {str(e)}")

def export_to_csv(symbol, data_type, adjust, period, date, preview_data):
    """将数据导出为CSV"""
    if preview_data is None or preview_data.empty:
        # 如果预览数据为空，则重新获取数据
        df = get_stock_data(symbol, data_type, adjust, period, date)
    else:
        df = preview_data
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    
    if data_type == 'daily':
        filename = f"stock_daily_{symbol}_{adjust}_{timestamp}.csv"
    else:
        period_str = f"{period}min" if period else "minutely"
        filename = f"stock_minutely_{symbol}_{period_str}_{timestamp}.csv"
    
    filepath = os.path.join("/workspace", filename)
    df.to_csv(filepath, index=False, encoding='utf-8-sig')
    
    return filepath, f"数据已成功导出到: {filename}"

def update_period_visibility(data_type):
    """根据数据类型更新周期选择器的可见性"""
    if data_type == 'minutely':
        return gr.update(visible=True)
    else:
        return gr.update(visible=False)

def update_date_visibility(data_type):
    """根据数据类型更新日期选择器的可见性"""
    if data_type == 'minutely':
        return gr.update(visible=True)
    else:
        return gr.update(visible=False)

def update_adjust_visibility(data_type):
    """根据数据类型更新复权选项的可见性"""
    if data_type == 'daily':
        return gr.update(visible=True)
    else:
        return gr.update(visible=False)

def preview_data(symbol, data_type, adjust, period, date):
    """预览数据"""
    if not symbol:
        raise gr.Error("请输入股票代码")
    
    try:
        df = get_stock_data(symbol, data_type, adjust, period, date)
        
        # 返回数据框和统计信息
        stats = f"数据记录数: {len(df)}, 时间范围: {df.iloc[0, 0]} 至 {df.iloc[-1, 0]}" if not df.empty else "无数据"
        return df, stats
    except Exception as e:
        raise gr.Error(f"获取数据失败: {str(e)}")

# 创建Gradio界面
with gr.Blocks(title="股票数据获取工具") as demo:
    gr.Markdown("# 📈 股票数据获取与导出工具")
    gr.Markdown("支持A股日线数据和分时数据的获取与CSV导出")
    
    with gr.Row():
        with gr.Column():
            symbol = gr.Textbox(label="股票代码", placeholder="例如: 000001 或 600000", value="000001")
            data_type = gr.Radio(
                choices=[("日线数据", "daily"), ("分时数据", "minutely")], 
                label="数据类型", 
                value="daily"
            )
            adjust = gr.Radio(
                choices=["未复权", "前复权", "后复权"], 
                label="复权方式", 
                value="未复权",
                visible=True
            )
            period = gr.Dropdown(
                choices=[1, 5, 15, 30, 60], 
                label="分时周期(分钟)", 
                value=5,
                visible=False
            )
            date = gr.Textbox(
                label="指定日期(分时数据)", 
                placeholder="YYYY-MM-DD", 
                visible=False
            )
            
            with gr.Row():
                preview_btn = gr.Button("📊 预览数据", variant="primary")
                export_btn = gr.Button("💾 导出CSV", variant="secondary")
    
    with gr.Row():
        with gr.Column():
            gr.Markdown("### 📊 数据预览")
            data_preview = gr.Dataframe(headers=None, interactive=False, max_height=200)
            stats_output = gr.Textbox(label="数据统计", interactive=False)
        
        with gr.Column():
            gr.Markdown("### 📁 导出结果")
            file_output = gr.File(label="下载CSV文件")
            status_output = gr.Textbox(label="状态信息", interactive=False)
    
    # 事件绑定
    data_type.change(
        fn=update_period_visibility,
        inputs=data_type,
        outputs=period
    )
    
    data_type.change(
        fn=update_date_visibility,
        inputs=data_type,
        outputs=date
    )
    
    data_type.change(
        fn=update_adjust_visibility,
        inputs=data_type,
        outputs=adjust
    )
    
    preview_btn.click(
        fn=preview_data,
        inputs=[symbol, data_type, adjust, period, date],
        outputs=[data_preview, stats_output]
    )
    
    export_btn.click(
        fn=export_to_csv,
        inputs=[symbol, data_type, adjust, period, date, data_preview],
        outputs=[file_output, status_output]
    )

if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", server_port=7860, share=True)