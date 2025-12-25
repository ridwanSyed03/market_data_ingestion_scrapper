from typing import List, Optional, Dict, Union
from datetime import datetime
from pydantic import BaseModel, Field

class Website(BaseModel):
    url: str
    isPrimary: str


class Location(BaseModel):
    city: str
    state: str
    country: str
    continent: str


class EditorRating(BaseModel):
    rationale: Optional[str]
    rating: Optional[int]
    lastUpdatedDate: Optional[datetime]


class KeyPerson(BaseModel):
    personId: str
    firstName: str
    lastName: str
    designation: str


class MobileApp(BaseModel):
    appCount: Optional[int]
    totalDownloads: Optional[int]
    totalReviews: Optional[int]
    weightedRatings: Optional[float]


class Company(BaseModel):
    companyId: str
    name: str

    logo: Optional[str]
    website: Optional[List[Website]]
    foundedYear: Optional[int]
    shortDescription: Optional[str]
    detailedDescription: Optional[str]
    locations: Optional[List[Location]]
    geosServed: Optional[Dict]
    stage: Optional[str]
    isAcquirer: Optional[str]
    hasInvestment: Optional[str]
    hasFemaleFounder: Optional[str]
    editorRating: Optional[EditorRating]
    keyPeople: Optional[List[KeyPerson]]
    geoRelevance: Optional[bool]
    primaryTaxonomy: Optional[List]
    otherTaxonomy: Optional[List]
    legalEntities: Optional[List]
    socialMedia: Optional[Dict]
    mobileApp: Optional[MobileApp]
    tracxnScore: Optional[Dict]
    tracxnInvestmentScore: Optional[Dict]
    investmentCount: Optional[int]
    statusUpdatedDate: Optional[datetime]
    peopleBackgroundFlags: Optional[List]
    createdAt: Optional[datetime]
    updatedAt: Optional[datetime]

    class Config:
        extra = "allow"

