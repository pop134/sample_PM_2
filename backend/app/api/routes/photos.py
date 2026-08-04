"""Progress photo upload & gallery (WBS 1.2.3).

This is a local-filesystem implementation of the upload/storage flow. In
production the signed-URL + object-storage + thumbnail pipeline replaces the
file write here, but the metadata model and gallery endpoints stay the same.
"""

import uuid
from datetime import date
from pathlib import Path

from fastapi import APIRouter, File, Form, HTTPException, UploadFile, status
from sqlalchemy import select

from app.deps import CurrentUser, DbSession
from app.models.measurement import ProgressPhoto
from app.schemas.measurement import ProgressPhotoRead

router = APIRouter()

UPLOAD_ROOT = Path("uploads")
ALLOWED_TYPES = {"image/jpeg", "image/png", "image/webp"}


@router.post("", response_model=ProgressPhotoRead, status_code=status.HTTP_201_CREATED)
async def upload_photo(
    current_user: CurrentUser,
    db: DbSession,
    taken_on: date = Form(...),
    caption: str | None = Form(default=None),
    file: UploadFile = File(...),
) -> ProgressPhoto:
    if file.content_type not in ALLOWED_TYPES:
        raise HTTPException(
            status.HTTP_415_UNSUPPORTED_MEDIA_TYPE,
            f"Unsupported image type: {file.content_type}",
        )

    user_dir = UPLOAD_ROOT / str(current_user.id)
    user_dir.mkdir(parents=True, exist_ok=True)
    suffix = Path(file.filename or "").suffix or ".jpg"
    dest = user_dir / f"{uuid.uuid4().hex}{suffix}"
    dest.write_bytes(await file.read())

    photo = ProgressPhoto(
        user_id=current_user.id,
        taken_on=taken_on,
        file_path=str(dest),
        caption=caption,
    )
    db.add(photo)
    db.commit()
    db.refresh(photo)
    return photo


@router.get("", response_model=list[ProgressPhotoRead])
def list_photos(current_user: CurrentUser, db: DbSession) -> list[ProgressPhoto]:
    return list(
        db.scalars(
            select(ProgressPhoto)
            .where(ProgressPhoto.user_id == current_user.id)
            .order_by(ProgressPhoto.taken_on.desc())
        ).all()
    )


@router.delete("/{photo_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_photo(photo_id: int, current_user: CurrentUser, db: DbSession) -> None:
    photo = db.get(ProgressPhoto, photo_id)
    if photo is None or photo.user_id != current_user.id:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Photo not found")
    Path(photo.file_path).unlink(missing_ok=True)
    db.delete(photo)
    db.commit()
