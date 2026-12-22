from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from . import models, schemas
from .database import get_session

router = APIRouter(prefix="/advertisement", tags=["advertisement"])


@router.post("", response_model=schemas.AdvertisementOut,
             status_code=status.HTTP_201_CREATED)
async def create_ad(payload: schemas.AdvertisementCreate,
                    session: AsyncSession = Depends(get_session)):
    ad = models.Advertisement(**payload.model_dump())
    session.add(ad)
    await session.commit()
    await session.refresh(ad)
    return ad


@router.get("", response_model=list[schemas.AdvertisementOut])
async def list_ads(title: str | None = None,
                   author: str | None = None,
                   price__gte: float | None = None,
                   price__lte: float | None = None,
                   session: AsyncSession = Depends(get_session)):
    stmt = select(models.Advertisement)
    if title:
        stmt = stmt.where(models.Advertisement.title.ilike(f"%{title}%"))
    if author:
        stmt = stmt.where(models.Advertisement.author.ilike(f"%{author}%"))
    if price__gte is not None:
        stmt = stmt.where(models.Advertisement.price >= price__gte)
    if price__lte is not None:
        stmt = stmt.where(models.Advertisement.price <= price__lte)
    result = await session.scalars(stmt)
    return list(result)


@router.get("/{ad_id}", response_model=schemas.AdvertisementOut)
async def get_ad(ad_id: int,
                 session: AsyncSession = Depends(get_session)):
    ad = (await session.scalars(
        select(models.Advertisement).where(models.Advertisement.id == ad_id)
    )).first()
    if ad is None:
        raise HTTPException(status_code=404, detail="Advertisement not found")
    return ad


@router.patch("/{ad_id}", response_model=schemas.AdvertisementOut)
async def update_ad(ad_id: int,
                    payload: schemas.AdvertisementUpdate,
                    session: AsyncSession = Depends(get_session)):
    ad = (await session.scalars(
        select(models.Advertisement).where(models.Advertisement.id == ad_id)
    )).first()
    if ad is None:
        raise HTTPException(status_code=404, detail="Advertisement not found")
    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(ad, field, value)
    await session.commit()
    await session.refresh(ad)
    return ad


@router.delete("/{ad_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_ad(ad_id: int,
                    session: AsyncSession = Depends(get_session)):
    ad = (await session.scalars(
        select(models.Advertisement).where(models.Advertisement.id == ad_id)
    )).first()
    if ad is None:
        raise HTTPException(status_code=404, detail="Advertisement not found")
    await session.delete(ad)
    await session.commit()
