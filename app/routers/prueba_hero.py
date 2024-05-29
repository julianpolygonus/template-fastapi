from fastapi import APIRouter, Depends, HTTPException, Query
from sqlmodel import Session, select
from app.dependencies import get_session
from app.schemas.prueba_hero import Hero_test_Create, Hero_test_Public, Hero_test_Update
from app.models.prueba_hero_model import Hero_test

router = APIRouter()

@router.post("/heroes_test/", response_model=Hero_test_Public, tags=["Heroes-test"])
def create_hero(*, session: Session = Depends(get_session), hero: Hero_test_Create):
    db_hero = Hero_test.model_validate(hero)
    session.add(db_hero)
    session.commit()
    session.refresh(db_hero)
    return db_hero


@router.get("/heroes_test/", response_model=list[Hero_test_Public], tags=["Heroes-test"])
def read_heroes(
    *,
    session: Session = Depends(get_session),
    offset: int = 0,
    limit: int = Query(default=100, le=100),
):
    heroes = session.exec(select(Hero_test).offset(offset).limit(limit)).all()
    return heroes


@router.get("/heroes_test/{hero_id}", response_model=Hero_test_Public, tags=["Heroes-test"])
def read_hero(*, session: Session = Depends(get_session), hero_id: int):
    hero = session.get(Hero_test, hero_id)
    if not hero:
        raise HTTPException(status_code=404, detail="Hero not found")
    return hero


@router.patch("/heroes_test/{hero_id}", response_model=Hero_test_Public, tags=["Heroes-test"])
def update_hero(
    *, session: Session = Depends(get_session), hero_id: int, hero: Hero_test_Update
):
    db_hero = session.get(Hero_test, hero_id)
    if not db_hero:
        raise HTTPException(status_code=404, detail="Hero not found")
    hero_data = hero.model_dump(exclude_unset=True)
    for key, value in hero_data.items():
        setattr(db_hero, key, value)
    session.add(db_hero)
    session.commit()
    session.refresh(db_hero)
    return db_hero


@router.delete("/heroes_test/{hero_id}", tags=["Heroes-test"])
def delete_hero(*, session: Session = Depends(get_session), hero_id: int):
    hero = session.get(Hero_test, hero_id)
    if not hero:
        raise HTTPException(status_code=404, detail="Hero not found")
    session.delete(hero)
    session.commit()
    return {"ok": True}