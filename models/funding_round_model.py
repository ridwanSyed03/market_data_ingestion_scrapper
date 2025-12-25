from typing import List, Optional, Union
from datetime import datetime
from pydantic import BaseModel, Field

# --------------------
# Common Types
# --------------------
Number = Union[int, float]

# --------------------
# Funding Amount
# -------------------- 
class FundingAmount(BaseModel):
    value: Number


class CurrencyAmount(BaseModel):
    value: Optional[Number] = None


class AmountByCurrency(BaseModel):
    USD: Optional[CurrencyAmount] = None
    INR: Optional[CurrencyAmount] = None
    EUR: Optional[CurrencyAmount] = None
    GBP: Optional[CurrencyAmount] = None
    SGD: Optional[CurrencyAmount] = None

# --------------------
# Investors & Facilitators
# --------------------
class Investor(BaseModel):
    investorId: str
    investorType: str
    idx: int

    isFirstInvestment: Optional[bool] = None
    isLead: Optional[bool] = None
    domain: Optional[str] = None


class Facilitator(BaseModel):
    id: str
    type: str
    idx: int

    domain: Optional[str] = None
    isLead: Optional[bool] = None

# --------------------
# Valuation Models
# --------------------
class ValuationAmount(BaseModel):
    value: Optional[Number] = None
    min: Optional[Number] = None
    max: Optional[Number] = None


class ValuationCurrencyAmount(BaseModel):
    value: Optional[Number] = None
    min: Optional[Number] = None
    max: Optional[Number] = None


class ValuationAmountByCurrency(BaseModel):
    USD: Optional[ValuationCurrencyAmount] = None
    INR: Optional[ValuationCurrencyAmount] = None
    EUR: Optional[ValuationCurrencyAmount] = None
    GBP: Optional[ValuationCurrencyAmount] = None
    SGD: Optional[ValuationCurrencyAmount] = None


class ValuationBlock(BaseModel):
    baseCurrency: Optional[str] = None
    amount: Optional[ValuationAmount] = None
    normalizedAmount: Optional[ValuationAmount] = None
    amountInOtherCurrencies: Optional[ValuationAmountByCurrency] = None

# --------------------
# FINAL FundingRound Model
# --------------------
class FundingRound(BaseModel):
    companyIds: List[str]
    name: str
    date: datetime
    currency: str

    amount: FundingAmount
    amountInOtherCurrencies: Optional[AmountByCurrency] = None

    investorList: List[Investor]
    facilitatorsList: Optional[List[Facilitator]] = None

    revenueMultiple: Optional[Number] = None
    valuation: Optional[ValuationBlock] = None

    createdAt: datetime
    id: Optional[str] = Field(None, alias="_id")
