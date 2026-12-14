import io
from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import StreamingResponse
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import BuildRun, CapabilityDefinition, ExtensionProject
from app.schemas import ExtensionProjectCreate, ExtensionProjectRead
from app.services.generator import build_mcp_package

router = APIRouter(prefix="/extensions/projects", tags=["extensions"])

@router.post("", response_model=ExtensionProjectRead, status_code=201)
def create_project(payload: ExtensionProjectCreate, db: Session = Depends(get_db)):
    project = ExtensionProject(name=payload.name, slug=payload.slug, description=payload.description, target_type=payload.target_type)
    project.capabilities = [CapabilityDefinition(**cap.model_dump()) for cap in payload.capabilities]
    db.add(project)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="Project slug already exists")
    db.refresh(project)
    return project

@router.get("", response_model=list[ExtensionProjectRead])
def list_projects(db: Session = Depends(get_db)):
    return list(db.scalars(select(ExtensionProject).order_by(ExtensionProject.created_at.desc())).all())

@router.get("/{project_id}", response_model=ExtensionProjectRead)
def get_project(project_id: str, db: Session = Depends(get_db)):
    project = db.get(ExtensionProject, project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    return project

@router.post("/{project_id}/generate")
def generate_project(project_id: str, db: Session = Depends(get_db)):
    project = db.get(ExtensionProject, project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    package, digest = build_mcp_package(project)
    db.add(BuildRun(project_id=project.id, status="generated", artifact_sha256=digest))
    db.commit()
    return StreamingResponse(io.BytesIO(package), media_type="application/zip", headers={"Content-Disposition": f'attachment; filename="{project.slug}-mcp.zip"', "X-Artifact-SHA256": digest})
