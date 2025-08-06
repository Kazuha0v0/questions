import sqlite3
import pandas as pd
import os
from data_fetcher import get_all_stocks_daily

DB_PATH = os.path.join(os.path.dirname(__file__), 'instance', 'stock.db')
TABLE_NAME = 'a_stock_daily'

def save_to_db(df):
    with sqlite3.connect(DB_PATH) as conn:
        df.to_sql(TABLE_NAME, conn, if_exists='replace', index=False)

def append_to_db(df):
    with sqlite3.connect(DB_PATH) as conn:
        df.to_sql(TABLE_NAME, conn, if_exists='append', index=False)

def read_from_db():
    if not os.path.exists(DB_PATH):
        return pd.DataFrame()  # 数据库文件不存在
    with sqlite3.connect(DB_PATH) as conn:
        try:
            df = pd.read_sql(f'SELECT * FROM {TABLE_NAME}', conn)
        except Exception:
            return pd.DataFrame()
    return df

def check_db_integrity():
    try:
        df = read_from_db()
        if df.empty or 'code' not in df.columns or '日期' not in df.columns or not pd.to_datetime(df['日期'], errors='coerce').notna().all():
            return False
        return True
    except Exception:
        return False

def init_db_if_empty():
    """
    如果数据库为空或不存在，自动全量抓取并保存
    """
    if not check_db_integrity():
        print("数据库不存在或为空，正在全量初始化...")
        df = get_all_stocks_daily()
        if not df.empty:
            save_to_db(df)
            print("数据库初始化完成。")
        else:
            print("初始化失败，未获取到数据。")
    else:
        print("数据库已存在且完整，无需初始化。")

if __name__ == "__main__":
    init_db_if_empty()
