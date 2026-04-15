"""
Flask 라우트
"""
from flask import Blueprint, render_template, request, jsonify, send_file
from pathlib import Path
import config
from application.발주서_생성_유스케이스 import 발주서_생성_유스케이스

bp = Blueprint("main", __name__)
_유스케이스 = 발주서_생성_유스케이스(config.발주서원본_DIR, config.UPLOAD_DIR)


@bp.route("/")
def index():
    return render_template("발주서_생성.html")


@bp.route("/api/발주서/생성", methods=["POST"])
def 발주서_생성():
    result = _유스케이스.실행(request.form, request.files)

    if not result["success"]:
        return jsonify(result), 400

    return send_file(
        result["버퍼"],
        as_attachment=True,
        download_name=result["파일명"],
        mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    )
