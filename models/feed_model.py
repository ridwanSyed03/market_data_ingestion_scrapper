from typing import List, Optional, Dict, Union
from datetime import datetime
from pydantic import BaseModel, Field

class Geo(BaseModel):
    id: str
    name: str
    type: str


class PracticeArea(BaseModel):
    id: str
    name: str


class Feed(BaseModel):
    feedId: str
    name: str
    primaryGeo: Geo
    createdAt: datetime

    description: Optional[str]
    definition: Optional[str]
    includes: Optional[str]
    excludes: Optional[str]
    practiceAreas: Optional[List[PracticeArea]]
    updatedAt: Optional[datetime]
