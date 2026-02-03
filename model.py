from pydantic import BaseModel
from typing import List, Optional

class PatientData(BaseModel):
    age: int
    symptoms: List[str]
    systolic_bp: int
    diastolic_bp: int
    heart_rate: int
    temperature: float
    conditions: Optional[List[str]] = []
