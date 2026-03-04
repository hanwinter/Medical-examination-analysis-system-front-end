from typing import Any, Dict

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import SessionLocal
from app.service.analysis_service import AnalysisService


router = APIRouter(prefix="/api", tags=["analysis"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/analyze")
def analyze(exam_data: Dict[str, Any], db: Session = Depends(get_db)):
    """
    个人体检数据分析入口。

    exam_data 示例：
    {
      "age": 45,
      "gender": "male",
      "sbp": 140,
      "dbp": 90,
      "bmi": 28.5,
      ...
    }
    """
    service = AnalysisService(db)
    return service.analyze(exam_data)

