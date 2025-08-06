# A股日频行情数据管理

本项目包含4个主要Python文件，实现了A股日频行情数据的获取、SQL存储、增量更新、容错恢复和数据校验。

## 文件说明

- `data_fetcher.py`：使用 akshare 获取近1年全A股日频行情数据。
- `db_manager.py`：负责sqlite数据库的保存、追加、读取和完整性校验。
- `data_increment.py`：每日收盘后增量添加新数据。
- `data_recover.py`：数据库丢失时自动全量恢复。

## 依赖

- akshare
- pandas

请先安装依赖：

```
pip install akshare pandas
```

## 使用方法

1. 全量获取并保存数据：
   - 运行 `data_fetcher.py` 获取数据
   - 用 `db_manager.py` 的 `save_to_db` 保存
2. 增量更新：
   - 每日收盘后运行 `data_increment.py`
3. 数据库丢失时恢复：
   - 运行 `data_recover.py`
4. 数据校验：
   - 运行 `db_manager.py` 的 `check_db_integrity()`

数据库文件默认保存在 `instance/users.db`。
