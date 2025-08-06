from data_fetcher import get_all_stocks_daily
from db_manager import save_to_db, check_db_integrity
import logging

# 设置日志记录
logging.basicConfig(filename="data_recover.log", level=logging.INFO)

def recover_db():
    if check_db_integrity():
        print("数据库完整，无需恢复。")
        logging.info("数据库完整，无需恢复")
        return
    print("数据库损坏或丢失，正在全量恢复...")
    logging.warning("数据库损坏或丢失，开始全量恢复...")
    
    df = get_all_stocks_daily()
    if not df.empty:
        save_to_db(df)
        print("数据库已全量恢复。")
        logging.info("数据库已全量恢复")
    else:
        print("恢复失败，未获取到数据。")
        logging.error("恢复失败，未获取到数据")

if __name__ == "__main__":
    recover_db()
