from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app import models, schemas
from app.database import get_db

router = APIRouter(prefix="/advertisement", tags=["advertisement"])


@router.post("", response_model=schemas.AdvertisementOut, status_code=201)
def create_ad(data: schemas.AdvertisementCreate, db: Session = Depends(get_db)):
    ad = models.Advertisement(**data.model_dump())
    db.add(ad)
    db.commit()
    db.refresh(ad)
    return ad


@router.get("", response_model=list[schemas.AdvertisementOut])
def list_ads(
    title: str | None = None,
    author: str | None = None,
    price__gte: float | None = None,
    price__lte: float | None = None,
    db: Session = Depends(get_db),
):
    stmt = select(models.Advertisement)
    if title:
        stmt = stmt.where(models.Advertisement.title.ilike(f"%{title}%"))
    if author:
        stmt = stmt.where(models.Advertisement.author.ilike(f"%{author}%"))
    if price__gte is not None:
        stmt = stmt.where(models.Advertisement.price >= price__gte)
    if price__lte is not None:
        stmt = stmt.where(models.Advertisement.price <= price__lte)
    return list(db.scalars(stmt))


@router.get("/{ad_id}", response_model=schemas.AdvertisementOut)
def get_ad(ad_id: int, db: Session = Depends(get_db)):
    ad = db.get(models.Advertisement, ad_id)
    if ad is None:
        raise HTTPException(status_code=404, detail="Advertisement not found")
    return ad


@router.patch("/{ad_id}", response_model=schemas.AdvertisementOut)
def update_ad(
    ad_id: int, data: schemas.AdvertisementUpdate, db: Session = Depends(get_db)
):
    ad = db.get(models.Advertisement, ad_id)
    if ad is None:
        raise HTTPException(status_code=404, detail="Advertisement not found")
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(ad, field, value)
    db.commit()
    db.refresh(ad)
    return ad


@router.delete("/{ad_id}", status_code=204)
def delete_ad(ad_id: int, db: Session = Depends(get_db)):
    ad = db.get(models.Advertisement, ad_id)
    if ad is None:
        raise HTTPException(status_code=404, detail="Advertisement not found")
    db.delete(ad)
    db.commit()
