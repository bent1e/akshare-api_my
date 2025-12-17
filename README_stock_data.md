# 股票历史数据获取工具

这是一个简单的Python工具，用于获取中国A股市场的历史日线数据并保存为CSV格式。

## 功能特点

- 支持获取任意A股股票的历史日线数据
- 支持多种复权方式：不复权、前复权、后复权
- 自动识别股票市场（上海/深圳）
- 一键导出完整的股票历史数据
- 支持命令行和交互式两种使用方式

## 安装依赖

```bash
pip install akshare pandas
```

## 使用方法

### 方法一：交互式使用
```bash
python simple_stock_csv_exporter.py
```

### 方法二：命令行使用
```bash
# 获取不复权数据
python simple_stock_csv_exporter.py 000001

# 获取前复权数据
python simple_stock_csv_exporter.py 000001 --adjust qfq

# 获取后复权数据
python simple_stock_csv_exporter.py 000001 --adjust hfq

# 指定输出目录
python simple_stock_csv_exporter.py 600000 --adjust qfq --output-dir /path/to/output
```

### 方法三：在代码中直接调用
```python
from simple_stock_csv_exporter import simple_export

# 导出平安银行不复权数据
simple_export('000001', '')  # 不复权
simple_export('000001', 'qfq')  # 前复权
simple_export('000001', 'hfq')  # 后复权
```

## 参数说明

- `symbol`: 股票代码，例如 `000001`, `600000`
- `--adjust`: 复权方式
  - `''` (空): 不复权
  - `qfq`: 前复权
  - `hfq`: 后复权
- `--output-dir`: 输出目录，默认为当前目录

## 输出文件格式

CSV文件包含以下列：
- 日期: 交易日期
- 股票代码: 股票代码
- 开盘: 开盘价
- 收盘: 收盘价
- 最高: 最高价
- 最低: 最低价
- 成交量: 成交量
- 成交额: 成交额
- 振幅: 振幅
- 涨跌幅: 涨跌幅
- 涨跌额: 涨跌额
- 换手率: 换手率

## 注意事项

1. 数据来源：东方财富、新浪财经等
2. 历史数据通常从1990年开始
3. 股票代码格式为6位数字
4. 对于网络请求，可能存在访问限制，建议不要频繁请求
5. 数据仅供参考，投资需谨慎

## 示例

```bash
# 获取平安银行(000001)所有历史数据（不复权）
python simple_stock_csv_exporter.py 000001

# 获取浦发银行(600000)前复权历史数据
python simple_stock_csv_exporter.py 600000 --adjust qfq
```