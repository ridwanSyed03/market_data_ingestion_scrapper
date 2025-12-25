from typing import List, Optional, Dict, Union
from datetime import datetime
from pydantic import BaseModel, Field

class Money(BaseModel):
    amount: Optional[float]
    normalizedAmount: Optional[float]


class Facilitator(BaseModel):
    id: Optional[str]
    notablePeople: Optional[str]
    type: Optional[str]
    isPrimary: Optional[bool]
    idx: Optional[int]


class Acquirer(BaseModel):
    companyId: str
    type: Optional[str]
    stakesAcquired: Optional[float]
    totalAmountPaid: Optional[Money]
    amountPaidInCash: Optional[Money]
    amountPaidInStock: Optional[Money]
    facilitators: Optional[List[Facilitator]]


class Seller(BaseModel):
    companyId: str
    type: Optional[str]
    facilitators: Optional[List[Facilitator]]


class Valuation(BaseModel):
    amount: Optional[float]
    normalizedAmount: Optional[float]


class Acquisition(BaseModel):
    acquisitionId: str
    acquirerCompanyId: str
    announcementDate: datetime
    createdAt: datetime

    domainName: Optional[str]
    currency: Optional[str]
    totalAmountPaid: Optional[float]
    amountPaidInStock: Optional[float]
    amountPaidInCash: Optional[float]
    synopsis: Optional[str]
    acquisitionType: Optional[str]
    boardApprovalDate: Optional[datetime]
    completionDate: Optional[datetime]
    stakesAcquired: Optional[str]
    valuation: Optional[Valuation]
    sharePrice: Optional[Valuation]
    prominenceFactor: Optional[str]
    acquirers: Optional[List[Acquirer]]
    sellers: Optional[List[Seller]]
