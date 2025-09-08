from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class Case(Base):
    __tablename__ = "cases"

    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(String, index=True)
    patient_name = Column(String, nullable=True)
    patient_age = Column(String, nullable=True)
    patient_sex = Column(String, nullable=True)
    severity_score = Column(Float)
    timestamp = Column(DateTime)
    status = Column(String)
    thumbnail_path = Column(String)
    file_name = Column(String)  

    def as_dict(self):
        return {
            "id": self.id,
            "patient_id": self.patient_id,
            "patient_name": self.patient_name,
            "patient_age": self.patient_age,
            "patient_sex": self.patient_sex,
            "severity_score": self.severity_score,
            "timestamp": self.timestamp.isoformat() if self.timestamp else None,
            "status": self.status,
            "thumbnail_path": self.thumbnail_path,
            "file_name": self.file_name   
        }