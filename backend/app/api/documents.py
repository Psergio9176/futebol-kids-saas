from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.session import get_db
from app.core.security import get_current_user
from app.core.deps import get_document_repository
from app.models.user import User
from app.models.document import Document
from app.repositories.document_repository import DocumentRepository
from app.schemas.document import DocumentCreate, DocumentResponse
from app.utils.s3 import upload_file

router = APIRouter(prefix="/documents", tags=["Documentos"])


@router.get("/{student_id}", response_model=list[DocumentResponse])
async def list_documents(
    student_id: UUID,
    current_user: User = Depends(get_current_user),
    document_repo: DocumentRepository = Depends(get_document_repository),
):
    documents = await document_repo.get_by_student(student_id)
    return documents


@router.post("", response_model=DocumentResponse, status_code=status.HTTP_201_CREATED)
async def upload_document(
    student_id: UUID,
    document_type: str,
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_user),
    document_repo: DocumentRepository = Depends(get_document_repository),
):
    file_url = await upload_file(file, f"documents/{student_id}/{file.filename}")

    document = Document(
        school_id=current_user.school_id,
        student_id=student_id,
        document_type=document_type,
        file_name=file.filename,
        file_url=file_url,
        file_size=str(file.size),
    )

    return await document_repo.create(document)


@router.delete("/{document_id}")
async def delete_document(
    document_id: UUID,
    current_user: User = Depends(get_current_user),
    document_repo: DocumentRepository = Depends(get_document_repository),
):
    document = await document_repo.get_by_id(document_id)

    if not document or document.school_id != current_user.school_id:
        raise HTTPException(status_code=404, detail="Documento não encontrado")

    await document_repo.delete(document)
    return {"message": "Documento removido com sucesso"}
