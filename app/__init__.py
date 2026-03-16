"""Flask アプリケーションファクトリ。"""

from flask import Flask
from sqlspec import SQLSpec
from sqlspec.adapters.sqlite import SqliteConfig
from sqlspec.extensions.flask import SQLSpecPlugin

DB_PATH = "/data/app.db"

sqlalchemy_spec: SQLSpec = SQLSpec()
plugin: SQLSpecPlugin
db_config: SqliteConfig


def create_app() -> Flask:
    """Flask アプリを生成し、SQLSpec と CRUD Blueprintを登録する。"""
    global plugin, db_config

    app = Flask(__name__)

    db_config = SqliteConfig(
        connection_config={"database": DB_PATH},
        extension_config={
            "flask": {
                "commit_mode": "autocommit",
                "session_key": "db",
            }
        },
    )
    sqlalchemy_spec.add_config(db_config)

    plugin = SQLSpecPlugin(sqlalchemy_spec, app)

    from app.database import init_db
    from app.routes import items_bp

    init_db(DB_PATH)

    app.register_blueprint(items_bp)

    return app
