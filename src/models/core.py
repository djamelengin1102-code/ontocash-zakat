"""Core domain models — aligned with ontocash-config.yaml v1.0.0"""

from __future__ import annotations

from datetime import date
from decimal import Decimal
from enum import Enum
from typing import Optional

from pydantic import BaseModel


class Currency(str, Enum):
    DZD = "DZD"  # الدينار الجزائري — العملة الموحدة


class AssetCategory(str, Enum):
    """IDs from ontocash-config.yaml → zakat_ontology"""
    CASH_LIQUIDITY = "CASH_LIQUIDITY"          # سيولة نقدية
    TRADE_GOODS = "TRADE_GOODS"                # عروض تجارة
    RECEIVABLES_GOOD = "RECEIVABLES_GOOD"      # ديون مرجوة
    FIXED_ASSETS = "FIXED_ASSETS"              # أصول ثابتة مستبعدة
    OTHER = "OTHER"


class CashFlowDirection(str, Enum):
    INFLOW = "INFLOW"    # تدفق داخل
    OUTFLOW = "OUTFLOW"  # تدفق خارج


class PipelineStatus(str, Enum):
    """workflow_statuses_notion from config"""
    GEMINI_INPUT = "1. إدخال Gemini"
    CHATGPT_CALC = "2. حساب ChatGPT"
    CLAUDE_AUDIT = "3. تدقيق وتقرير Claude"
    GITHUB_ARCHIVE = "4. مؤرشف في GitHub"


class CalendarType(str, Enum):
    LUNAR = "lunar"    # حول قمري → 2.5%
    SOLAR = "solar"    # سنة ميلادية → 2.577%


class Entity(BaseModel):
    id: str
    name: str
    type: str = "company"
    jurisdiction: str = "DZ"
    fiscal_year_start: Optional[date] = None


class Asset(BaseModel):
    id: str
    name: str
    value: Decimal
    currency: Currency = Currency.DZD
    category: AssetCategory = AssetCategory.OTHER
    is_zakatable: bool = True
    haul_start_date: Optional[date] = None
    valuation_method: str = "selling_price"  # أو nominal للسيولة
    notes: Optional[str] = None


class Liability(BaseModel):
    id: str
    name: str
    amount: Decimal
    currency: Currency = Currency.DZD
    due_date: Optional[date] = None
    is_current: bool = True  # خصوم حالة
    is_deductible_for_zakat: bool = True
    notes: Optional[str] = None


class CashFlow(BaseModel):
    id: str
    date: date
    amount: Decimal
    direction: CashFlowDirection
    category: str = "operating"
    description: Optional[str] = None
    related_account: Optional[str] = None
    pipeline_status: PipelineStatus = PipelineStatus.GEMINI_INPUT


class ZakatPeriod(BaseModel):
    id: str
    start_date: date
    end_date: date
    calendar_type: CalendarType = CalendarType.LUNAR
    total_zakatable: Decimal = Decimal("0")
    nisab: Decimal = Decimal("0")
    zakat_due: Decimal = Decimal("0")
    rate: Decimal = Decimal("0.025")
    status: str = "draft"
