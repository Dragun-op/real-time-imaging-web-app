from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class Case(Base):
    __tablename__ = "cases"

    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(String, index=True)
    severity_score = Column(Float)
    timestamp = Column(DateTime)
    status = Column(String)
    thumbnail_path = Column(String)

    def as_dict(self):
        return {
            "id": self.id,
            "patient_id": self.patient_id,
            "severity_score": self.severity_score,
            "timestamp": self.timestamp.isoformat(),
            "status": self.status,
            "thumbnail_path": self.thumbnail_path
        }
