from datetime import datetime
from typing import Optional, Literal
from pydantic import BaseModel, ConfigDict, EmailStr, Field


TicketStatus = Literal["Open", "In Progress", "Resolved", "Closed"]
TicketPriority = Literal["Low", "Medium", "High", "Urgent"]


class CategoryCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)


class CategoryOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    name: str


class TicketCreate(BaseModel):
    title: str = Field(min_length=3, max_length=200)
    description: str = Field(min_length=5)
    customer_name: str = Field(min_length=2, max_length=120)
    customer_email: EmailStr
    priority: TicketPriority = "Medium"
    category_id: Optional[int] = None


class TicketUpdate(BaseModel):
    title: Optional[str] = Field(default=None, min_length=3, max_length=200)
    description: Optional[str] = Field(default=None, min_length=5)
    customer_name: Optional[str] = Field(default=None, min_length=2, max_length=120)
    customer_email: Optional[EmailStr] = None
    status: Optional[TicketStatus] = None
    priority: Optional[TicketPriority] = None
    category_id: Optional[int] = None


class TicketAssign(BaseModel):
    assigned_agent: str = Field(min_length=2, max_length=120)


class TicketStatusUpdate(BaseModel):
    status: TicketStatus


class TicketOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    title: str
    description: str
    customer_name: str
    customer_email: str
    status: str
    priority: str
    assigned_agent: Optional[str]
    category_id: Optional[int]
    created_at: datetime
    updated_at: datetime


class ReplyCreate(BaseModel):
    author_name: str = Field(min_length=2, max_length=120)
    message: str = Field(min_length=1)


class ReplyOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    ticket_id: int
    author_name: str
    message: str
    created_at: datetime


class TicketSummary(BaseModel):
    total_tickets: int
    open_tickets: int
    in_progress_tickets: int
    resolved_tickets: int
    closed_tickets: int
