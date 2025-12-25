from typing import List, Optional, Dict
from datetime import datetime
from pydantic import BaseModel

CurrencyValue = Optional[float]


class CurrencyBreakdown(BaseModel):
    INR: Optional[CurrencyValue] = None
    USD: Optional[CurrencyValue] = None
    EUR: Optional[CurrencyValue] = None
    GBP: Optional[CurrencyValue] = None
    SGD: Optional[CurrencyValue] = None

    model_config = {
        "extra": "allow"
    }


class FinancialDataItem(BaseModel):
    fiscalDate: Optional[datetime] = None

    revenue: Optional[CurrencyBreakdown] = None
    netProfit: Optional[CurrencyBreakdown] = None
    ebitda: Optional[CurrencyBreakdown] = None
    equity: Optional[CurrencyBreakdown] = None
    liabilities: Optional[CurrencyBreakdown] = None
    assets: Optional[CurrencyBreakdown] = None
    cashFromOperatingActivities: Optional[CurrencyBreakdown] = None
    cashFromInvestingActivities: Optional[CurrencyBreakdown] = None
    netCashFromFinancingActivities: Optional[CurrencyBreakdown] = None
    valuation: Optional[CurrencyBreakdown] = None


    model_config = {
        "extra": "allow"
    }


class Financial(BaseModel):
    companyId: Optional[List[str]] = None
    legalEntityId: Optional[str] = None

    # year → any financial data
    data: Optional[Dict[str, FinancialDataItem]] = None

    createdAt: Optional[datetime] = None
    updatedAt: Optional[datetime] = None

    model_config = {
        "extra": "allow"
    }
