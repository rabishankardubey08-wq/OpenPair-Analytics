from flask import Blueprint, jsonify
from sqlalchemy import text
from app import db

main = Blueprint("main", __name__)


@main.get("/health")
def health():
    db.session.execute(text("SELECT 1"))
    return jsonify({"status": "ok", "database": "OpenPair_Analytics"})
