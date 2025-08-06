from data_fetcher import get_all_stocks_daily
from db_manager import append_to_db, read_from_db, init_db_if_empty
from datetime import datetime
import logging

logging.basicConfig(filename="data_increment.log", level=logging.INFO)

def update_incremental():
    # 确保数据库有数据
    init_db_if_empty()

    df_db = read_from_db()
    if df_db.empty:
        print("数据库为空，请先全量恢复！")
        logging.warning("数据库为空，无法进行增量更新")
        return

    last_date = df_db['日期'].max()
    today = datetime.today().strftime('%Y%m%d')
    if last_date >= today:
        print("数据已是最新，无需增量更新。")
        logging.info(f"数据已是最新，最后更新日期：{last_date}")
        return
    
    # 获取增量数据
    df_new = get_all_stocks_daily(start_date=last_date, end_date=today)
    if not df_new.empty:
        append_to_db(df_new)
        print(f"增量数据已添加，新增{len(df_new)}条记录。")
        logging.info(f"增量数据已添加，新增{len(df_new)}条记录")
    else:
        print("无新增数据。")
        logging.info("无新增数据")

if __name__ == "__main__":
    update_incremental()
