from fastapi import FastAPI, Depends, HTTPException, Path
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
from models import URL
from database import engine, session_local, base
from schemas import URLItem
import secrets

app = FastAPI(
    title="Генератор коротких ссылок",
    description="Это API предназначено для создания коротких ссылок, редиректов и получения статистики по ним.",
    version="1.0.0"
)

base.metadata.create_all(bind=engine)

def get_db():
    db = session_local()
    try:
        yield db
    finally:
        db.close()


@app.post("/shorten", summary="Создать короткую ссылку", description="Принимает URL и возвращает короткий код из 6 символов")
def shorten_url(url_item: URLItem, db: Session = Depends(get_db)):
    short_code = secrets.token_urlsafe(6)[:6]

    while db.query(URL).filter(URL.short_code == short_code).first():
        short_code = secrets.token_urlsafe(6)[:6]

    db_url = URL(short_code=short_code, original_url=url_item.original_url)
    db.add(db_url)
    db.commit()
    db.refresh(db_url)

    return {"short_code": short_code}

@app.get("/{short_code}", summary="Перенаправление по короткому коду", description="Перенаправляет на исходный URL, увеличивает счетчик переходов")
def redirect_to_url(short_code: str = Path(..., regex="^[a-zA-Z0-9_-]{6}$"), db: Session = Depends(get_db)):
    db_url = db.query(URL).filter(URL.short_code == short_code).first()

    if not db_url:
        raise HTTPException(status_code=404, detail="Не обнаружена ссылка")

    db_url.clicks += 1
    db.commit()

    return RedirectResponse(url=db_url.original_url)

@app.get("/stats/{short_code}", summary="Статистика по ссылке", description="Возвращает статистику ссылки (дата создание, кол-во переходов)")
def get_stats(short_code: str  = Path(..., regex="^[a-zA-Z0-9_-]{6}$"), db: Session = Depends(get_db)):
    db_url = db.query(URL).filter(URL.short_code == short_code).first()

    if not db_url:
        raise HTTPException(status_code=404, detail="Не обнаружена ссылка")

    return {
        "original_url": db_url.original_url,
        "created_at": db_url.created_at,
        "clicks": db_url.clicks
    }