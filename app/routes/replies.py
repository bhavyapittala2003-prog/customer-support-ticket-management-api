from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app import models, schemas

router = APIRouter(prefix="/tickets/{ticket_id}/replies", tags=["Ticket Replies"])


@router.post("/", response_model=schemas.ReplyOut, status_code=status.HTTP_201_CREATED)
def add_reply(
    ticket_id: int, payload: schemas.ReplyCreate, db: Session = Depends(get_db)
):
    ticket = db.query(models.Ticket).filter(models.Ticket.id == ticket_id).first()
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")

    reply = models.Reply(ticket_id=ticket_id, **payload.model_dump())
    db.add(reply)
    db.commit()
    db.refresh(reply)
    return reply


@router.get("/", response_model=list[schemas.ReplyOut])
def get_replies(ticket_id: int, db: Session = Depends(get_db)):
    ticket = db.query(models.Ticket).filter(models.Ticket.id == ticket_id).first()
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")

    return db.query(models.Reply).filter(
        models.Reply.ticket_id == ticket_id
    ).order_by(models.Reply.created_at.asc()).all()


@router.delete("/{reply_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_reply(ticket_id: int, reply_id: int, db: Session = Depends(get_db)):
    reply = db.query(models.Reply).filter(
        models.Reply.id == reply_id,
        models.Reply.ticket_id == ticket_id
    ).first()
    if not reply:
        raise HTTPException(status_code=404, detail="Reply not found")
    db.delete(reply)
    db.commit()
    return None
