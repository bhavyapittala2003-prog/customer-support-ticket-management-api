from typing import Optional
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.database import get_db
from app import models, schemas

router = APIRouter(prefix="/tickets", tags=["Tickets"])


@router.post("/", response_model=schemas.TicketOut, status_code=status.HTTP_201_CREATED)
def create_ticket(payload: schemas.TicketCreate, db: Session = Depends(get_db)):
    if payload.category_id is not None:
        category = db.query(models.Category).filter(
            models.Category.id == payload.category_id
        ).first()
        if not category:
            raise HTTPException(status_code=404, detail="Category not found")

    ticket = models.Ticket(**payload.model_dump())
    db.add(ticket)
    db.commit()
    db.refresh(ticket)
    return ticket


@router.get("/", response_model=list[schemas.TicketOut])
def get_tickets(
    status_filter: Optional[str] = Query(default=None, alias="status"),
    priority: Optional[str] = None,
    customer_email: Optional[str] = None,
    category_id: Optional[int] = None,
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=20, ge=1, le=100),
    db: Session = Depends(get_db),
):
    query = db.query(models.Ticket)
    if status_filter:
        query = query.filter(models.Ticket.status == status_filter)
    if priority:
        query = query.filter(models.Ticket.priority == priority)
    if customer_email:
        query = query.filter(models.Ticket.customer_email == customer_email)
    if category_id is not None:
        query = query.filter(models.Ticket.category_id == category_id)

    return query.order_by(models.Ticket.created_at.desc()).offset(skip).limit(limit).all()


@router.get("/summary", response_model=schemas.TicketSummary)
def ticket_summary(db: Session = Depends(get_db)):
    total = db.query(func.count(models.Ticket.id)).scalar() or 0

    def count_status(value: str) -> int:
        return db.query(func.count(models.Ticket.id)).filter(
            models.Ticket.status == value
        ).scalar() or 0

    return {
        "total_tickets": total,
        "open_tickets": count_status("Open"),
        "in_progress_tickets": count_status("In Progress"),
        "resolved_tickets": count_status("Resolved"),
        "closed_tickets": count_status("Closed"),
    }


@router.get("/{ticket_id}", response_model=schemas.TicketOut)
def get_ticket(ticket_id: int, db: Session = Depends(get_db)):
    ticket = db.query(models.Ticket).filter(models.Ticket.id == ticket_id).first()
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")
    return ticket


@router.put("/{ticket_id}", response_model=schemas.TicketOut)
def update_ticket(
    ticket_id: int, payload: schemas.TicketUpdate, db: Session = Depends(get_db)
):
    ticket = db.query(models.Ticket).filter(models.Ticket.id == ticket_id).first()
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")

    changes = payload.model_dump(exclude_unset=True)
    if "category_id" in changes and changes["category_id"] is not None:
        category = db.query(models.Category).filter(
            models.Category.id == changes["category_id"]
        ).first()
        if not category:
            raise HTTPException(status_code=404, detail="Category not found")

    for key, value in changes.items():
        setattr(ticket, key, value)

    db.commit()
    db.refresh(ticket)
    return ticket


@router.patch("/{ticket_id}/assign", response_model=schemas.TicketOut)
def assign_ticket(
    ticket_id: int, payload: schemas.TicketAssign, db: Session = Depends(get_db)
):
    ticket = db.query(models.Ticket).filter(models.Ticket.id == ticket_id).first()
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")
    ticket.assigned_agent = payload.assigned_agent
    db.commit()
    db.refresh(ticket)
    return ticket


@router.patch("/{ticket_id}/status", response_model=schemas.TicketOut)
def update_ticket_status(
    ticket_id: int,
    payload: schemas.TicketStatusUpdate,
    db: Session = Depends(get_db),
):
    ticket = db.query(models.Ticket).filter(models.Ticket.id == ticket_id).first()
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")
    ticket.status = payload.status
    db.commit()
    db.refresh(ticket)
    return ticket


@router.delete("/{ticket_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_ticket(ticket_id: int, db: Session = Depends(get_db)):
    ticket = db.query(models.Ticket).filter(models.Ticket.id == ticket_id).first()
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")
    db.delete(ticket)
    db.commit()
    return None
