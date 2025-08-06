import os
os.environ['HTTP_PROXY'] = ''
os.environ['HTTPS_PROXY'] = ''

import akshare as ak
import pandas as pd
from datetime import datetime, timedelta
import time
import logging

# 设置日志记录
logging.basicConfig(filename="data_fetcher.log", level=logging.INFO)

def get_all_stocks_daily(start_date=None, end_date=None):
    """
    获取近1年全A股日频行情数据
    返回DataFrame，包含所有A股的日行情，列名统一为英文
    """
    if end_date is None:
        end_date = datetime.today().strftime('%Y%m%d')
    if start_date is None:
        start_date = (datetime.today() - timedelta(days=365)).strftime('%Y%m%d')
    
    # 获取A股列表
    stock_list = ak.stock_info_a_code_name()
    all_data = []

    total = len(stock_list)
    for idx, code in enumerate(stock_list['code'], 1):
        for attempt in range(2):  # 最多重试一次
            try:
                df = ak.stock_zh_a_hist(
                    symbol=code,
                    period="daily",
                    start_date=start_date,
                    end_date=end_date,
                    adjust="qfq"
                )
                if not df.empty:
                    df['code'] = code
                    # 列名统一化
                    df.rename(columns={"日期": "date"}, inplace=True)
                    all_data.append(df)
                logging.info(f"[{idx}/{total}] 成功获取 {code} 数据")
                break
            except Exception as e:
                logging.error(f"[{idx}/{total}] 获取 {code} 失败: {e}")
                if attempt < 1:
                    time.sleep(1)  # 重试前等待
        time.sleep(0.5)  # 限速

    from db_manager import save_to_db
    if all_data:
        result = pd.concat(all_data, ignore_index=True)
        save_to_db(result)
        print("数据已保存到数据库。")
        return result
    else:
        print("抓取失败，未保存任何数据。")
        return pd.DataFrame()

if __name__ == "__main__":
    from db_manager import check_db_integrity
    if not check_db_integrity():
        print("数据库无有效数据，正在抓取并保存...")
        get_all_stocks_daily()
    else:
        print("数据库已存在有效数据，无需重复抓取。")
