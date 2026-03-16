"""DB初期化: itemsテーブルの作成。"""

import sqlite3


CREATE_ITEMS_TABLE = """
CREATE TABLE IF NOT EXISTS items (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    name        TEXT    NOT NULL,
    description TEXT,
    created_at  TEXT    DEFAULT (datetime('now', 'localtime'))
)
"""


def init_db(db_path: str) -> None:
    """アプリ起動時に items テーブルを作成する。

    リクエストコンテキスト外で実行されるため、
    sqlite3 を直接使用してテーブルを初期化する。

    Args:
        db_path: SQLite DBファイルのパス。
    """
    with sqlite3.connect(db_path) as conn:
        conn.execute(CREATE_ITEMS_TABLE)
        conn.commit()
