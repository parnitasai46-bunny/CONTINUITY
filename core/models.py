from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class OperationalRecord:
    record_id: str
    record_type: str
    description: str
    source: str
    timestamp: datetime
    status: Optional[str] = None


@dataclass
class SituationInsight:
    category: str
    message: str
    evidence: list[str]
    confidence: str


@dataclass
class Intervention:
    title: str
    reason: str
    priority: str
    owner: str
    dependency: str
    status: str = "Pending"