"""
발주 자동화 - Flask 진입점
실행: python app.py
"""
from flask import Flask
from presentation.routes import bp
import config

app = Flask(
    __name__,
    template_folder="presentation/templates",
    static_folder="static",
)
app.register_blueprint(bp)

if __name__ == "__main__":
    # 저장 폴더 없으면 생성
    config.발주서원본_DIR.mkdir(parents=True, exist_ok=True)
    config.UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

    print(f"서버 시작: http://localhost:{config.PORT}")
    print(f"저장 경로: {config.발주서원본_DIR}")
    app.run(host=config.HOST, port=config.PORT, debug=config.DEBUG)
