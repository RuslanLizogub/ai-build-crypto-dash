from __future__ import annotations

import os
from typing import Any

from fastapi import Depends, FastAPI, HTTPException, Response, status
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy import Select, func, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.db import get_db
from app.models import User, WatchlistItem
from app.schemas import (
    LoginRequest,
    RegisterRequest,
    TokenResponse,
    WatchlistCreateRequest,
    WatchlistItemResponse,
)
from app.security import create_access_token, decode_access_token, get_password_hash, verify_password


UNAUTHORIZED_EXCEPTION = HTTPException(
    status_code=status.HTTP_401_UNAUTHORIZED,
    detail="Unauthorized",
)
SYMBOL_LIMIT_PER_USER = 50
bearer_auth = HTTPBearer(auto_error=False)


def create_app() -> FastAPI:
    application = FastAPI(
        title="Crypto Watchlist API",
        version="0.3.0",
        description=(
            "MVP backend for authentication and personal watchlist management "
            "(access token only, no refresh token)."
        ),
    )
    frontend_origin = os.getenv("FRONTEND_ORIGIN", "http://localhost:3000")
    application.add_middleware(
        CORSMiddleware,
        allow_origins=[frontend_origin],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    @application.exception_handler(RequestValidationError)
    def request_validation_exception_handler(
        _request: Any, exc: RequestValidationError
    ) -> JSONResponse:
        first_error = exc.errors()[0] if exc.errors() else {}
        message = first_error.get("msg", "Invalid request")
        return JSONResponse(status_code=status.HTTP_400_BAD_REQUEST, content={"detail": message})

    @application.post(
        "/auth/register",
        status_code=status.HTTP_201_CREATED,
        response_model=TokenResponse,
        tags=["Auth"],
        summary="Register with email and password (auto-login)",
    )
    def register(payload: RegisterRequest, db: Session = Depends(get_db)) -> TokenResponse:
        existing_user = db.execute(
            select(User).where(func.lower(User.email) == payload.email.lower())
        ).scalar_one_or_none()
        if existing_user is not None:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Email already exists",
            )

        user = User(
            email=payload.email,
            password_hash=get_password_hash(payload.password),
        )
        db.add(user)
        try:
            db.commit()
        except IntegrityError as exc:
            db.rollback()
            if "unique" not in str(exc).lower():
                raise
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Email already exists",
            ) from None

        db.refresh(user)
        return TokenResponse(access_token=create_access_token(subject=str(user.id)))

    @application.post(
        "/auth/login",
        status_code=status.HTTP_200_OK,
        response_model=TokenResponse,
        tags=["Auth"],
        summary="Login with email and password",
    )
    def login(payload: LoginRequest, db: Session = Depends(get_db)) -> TokenResponse:
        user = db.execute(
            select(User).where(func.lower(User.email) == payload.email.lower())
        ).scalar_one_or_none()

        if user is None or not verify_password(payload.password, user.password_hash):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid credentials",
            )

        return TokenResponse(access_token=create_access_token(subject=str(user.id)))

    @application.get(
        "/watchlist",
        status_code=status.HTTP_200_OK,
        response_model=list[WatchlistItemResponse],
        tags=["Watchlist"],
        summary="Get current user's watchlist",
    )
    def get_watchlist(
        current_user: User = Depends(get_current_user),
        db: Session = Depends(get_db),
    ) -> list[WatchlistItem]:
        query: Select[tuple[WatchlistItem]] = select(WatchlistItem).where(
            WatchlistItem.user_id == current_user.id
        )
        query = query.order_by(WatchlistItem.created_at.asc(), WatchlistItem.id.asc())
        return list(db.execute(query).scalars().all())

    @application.post(
        "/watchlist",
        status_code=status.HTTP_201_CREATED,
        response_model=WatchlistItemResponse,
        tags=["Watchlist"],
        summary="Add a symbol to current user's watchlist",
    )
    def create_watchlist_item(
        payload: WatchlistCreateRequest,
        current_user: User = Depends(get_current_user),
        db: Session = Depends(get_db),
    ) -> WatchlistItem:
        user_symbols_count = db.execute(
            select(func.count(WatchlistItem.id)).where(WatchlistItem.user_id == current_user.id)
        ).scalar_one()
        if user_symbols_count >= SYMBOL_LIMIT_PER_USER:
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail="Watchlist limit reached (maximum 50 symbols per user)",
            )

        existing_item = db.execute(
            select(WatchlistItem).where(
                WatchlistItem.user_id == current_user.id,
                WatchlistItem.symbol == payload.symbol,
            )
        ).scalar_one_or_none()
        if existing_item is not None:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Symbol already exists for user",
            )

        item = WatchlistItem(user_id=current_user.id, symbol=payload.symbol)
        db.add(item)
        try:
            db.commit()
        except IntegrityError as exc:
            db.rollback()
            if "unique" not in str(exc).lower():
                raise
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Symbol already exists for user",
            ) from None

        db.refresh(item)
        return item

    @application.delete(
        "/watchlist/{id}",
        status_code=status.HTTP_204_NO_CONTENT,
        tags=["Watchlist"],
        summary="Delete a watchlist item by id",
    )
    def delete_watchlist_item(
        id: int,
        current_user: User = Depends(get_current_user),
        db: Session = Depends(get_db),
    ) -> Response:
        item = db.execute(
            select(WatchlistItem).where(
                WatchlistItem.id == id,
                WatchlistItem.user_id == current_user.id,
            )
        ).scalar_one_or_none()
        if item is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Watchlist item not found",
            )

        db.delete(item)
        db.commit()
        return Response(status_code=status.HTTP_204_NO_CONTENT)

    return application


def get_current_user(
    credentials: HTTPAuthorizationCredentials | None = Depends(bearer_auth),
    db: Session = Depends(get_db),
) -> User:
    if credentials is None:
        raise UNAUTHORIZED_EXCEPTION

    payload = decode_access_token(credentials.credentials)
    if payload is None:
        raise UNAUTHORIZED_EXCEPTION

    raw_subject = payload.get("sub")
    if raw_subject is None:
        raise UNAUTHORIZED_EXCEPTION
    try:
        user_id = int(raw_subject)
    except (TypeError, ValueError):
        raise UNAUTHORIZED_EXCEPTION from None

    user = db.get(User, user_id)
    if user is None:
        raise UNAUTHORIZED_EXCEPTION
    return user


app = create_app()
