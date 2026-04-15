"""
발주 자동화 - 설정 파일
경로가 바뀌면 이 파일만 수정
"""
import os
from pathlib import Path

BASE_DIR = Path(__file__).parent

# 브랜드별 외박스 기본 이미지 (원본 발주서에서 추출)
ILYON_외박스_기본이미지        = BASE_DIR / "assets" / "ilyon_외박스_기본이미지.png"
누아트스튜디오_외박스_기본이미지 = BASE_DIR / "assets" / "nuart_studio_외박스_기본이미지.png"

# 통합발주서원본 폴더 (저장 대상) - Docker 환경에서는 사용 안 함 (브라우저 다운로드)
발주서원본_DIR = Path(os.environ.get("발주서원본_DIR", str(BASE_DIR / "output")))

# 이미지 임시 업로드 폴더
UPLOAD_DIR = BASE_DIR / "uploads"

# Flask 설정
HOST = "0.0.0.0"
PORT = int(os.environ.get("PORT", 5000))
DEBUG = os.environ.get("DEBUG", "false").lower() == "true"
