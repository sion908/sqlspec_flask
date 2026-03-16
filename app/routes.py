"""items CRUD エンドポイント。"""

from flask import Blueprint, jsonify, request
from app import plugin

items_bp = Blueprint("items", __name__, url_prefix="/items")


@items_bp.get("/")
def list_items():
    """全アイテムを取得する。"""
    db = plugin.get_session()
    rows = db.execute("SELECT id, name, description, created_at FROM items ORDER BY id")
    items = list(rows.all() if rows else [])
    return jsonify(items), 200


@items_bp.post("/")
def create_item():
    """新規アイテムを作成する。"""
    data = request.get_json(silent=True) or {}
    name = data.get("name", "").strip()
    if not name:
        return jsonify({"error": "nameは必須です"}), 400

    description = data.get("description")
    db = plugin.get_session()
    db.execute(
        "INSERT INTO items (name, description) VALUES (?, ?)",
        (name, description),
    )

    row = db.execute(
        "SELECT id, name, description, created_at FROM items WHERE rowid = last_insert_rowid()"
    )
    created = row.one()
    return jsonify(created), 201


@items_bp.get("/<int:item_id>")
def get_item(item_id: int):
    """指定IDのアイテムを取得する。"""
    db = plugin.get_session()
    row = db.execute(
        "SELECT id, name, description, created_at FROM items WHERE id = ?",
        (item_id,),
    )
    result = row.one_or_none()
    if result is None:
        return jsonify({"error": "アイテムが見つかりません"}), 404
    return jsonify(result), 200


@items_bp.put("/<int:item_id>")
def update_item(item_id: int):
    """指定IDのアイテムを更新する。"""
    db = plugin.get_session()

    existing = db.execute(
        "SELECT id FROM items WHERE id = ?", (item_id,)
    ).one_or_none()
    if existing is None:
        return jsonify({"error": "アイテムが見つかりません"}), 404

    data = request.get_json(silent=True) or {}
    name = data.get("name", "").strip()
    if not name:
        return jsonify({"error": "nameは必須です"}), 400

    description = data.get("description")
    db.execute(
        "UPDATE items SET name = ?, description = ? WHERE id = ?",
        (name, description, item_id),
    )

    row = db.execute(
        "SELECT id, name, description, created_at FROM items WHERE id = ?",
        (item_id,),
    )
    return jsonify(row.one()), 200


@items_bp.delete("/<int:item_id>")
def delete_item(item_id: int):
    """指定IDのアイテムを削除する。"""
    db = plugin.get_session()

    existing = db.execute(
        "SELECT id FROM items WHERE id = ?", (item_id,)
    ).one_or_none()
    if existing is None:
        return jsonify({"error": "アイテムが見つかりません"}), 404

    db.execute("DELETE FROM items WHERE id = ?", (item_id,))
    return jsonify({"message": f"アイテム {item_id} を削除しました"}), 200
