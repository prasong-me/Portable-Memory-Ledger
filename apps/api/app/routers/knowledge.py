import hashlib
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import KnowledgeDocument
from app.schemas import KnowledgeCreate, KnowledgeRead

router = APIRouter(prefix="/knowledge", tags=["knowledge"])

@router.post("", response_model=KnowledgeRead, status_code=201)
def create_document(payload: KnowledgeCreate, db: Session = Depends(get_db)):
    digest = hashlib.sha256(payload.body.encode("utf-8")).hexdigest()
    duplicate = db.scalar(select(KnowledgeDocument).where(KnowledgeDocument.content_sha256 == digest))
    if duplicate:
        raise HTTPException(status_code=409, detail={"message": "Duplicate content", "id": duplicate.id})
    item = KnowledgeDocument(title=payload.title, body=payload.body, source_url=str(payload.source_url) if payload.source_url else None, content_sha256=digest)
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

@router.get("", response_model=list[KnowledgeRead])
def list_documents(q: str | None = None, db: Session = Depends(get_db)):
    stmt = select(KnowledgeDocument).order_by(KnowledgeDocument.created_at.desc())
    if q:
        stmt = stmt.where(KnowledgeDocument.title.ilike(f"%{q}%") | KnowledgeDocument.body.ilike(f"%{q}%"))
    return list(db.scalars(stmt.limit(100)).all())

@router.get("/{document_id}", response_model=KnowledgeRead)
def get_document(document_id: str, db: Session = Depends(get_db)):
    item = db.get(KnowledgeDocument, document_id)
    if not item:
        raise HTTPException(status_code=404, detail="Document not found")
    return item
