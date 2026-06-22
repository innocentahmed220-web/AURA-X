"""Automation & desktop-control routes."""

from __future__ import annotations

from fastapi import APIRouter
from pydantic import BaseModel

from aura_x.core.schemas import ActionResult
from aura_x.modules.automation import get_automation_service
from aura_x.modules.desktop import get_desktop_service

router = APIRouter(prefix="/automation", tags=["automation"])


class OpenUrlRequest(BaseModel):
    url: str


class SearchRequest(BaseModel):
    engine: str = "google"
    query: str


class FolderRequest(BaseModel):
    path: str


@router.post("/browser/open", response_model=ActionResult)
async def open_url(request: OpenUrlRequest) -> ActionResult:
    return await get_automation_service().browser.open_url(request.url)


@router.post("/browser/search", response_model=ActionResult)
async def search(request: SearchRequest) -> ActionResult:
    return await get_automation_service().browser.search(request.engine, request.query)


@router.post("/desktop/folder", response_model=ActionResult)
async def create_folder(request: FolderRequest) -> ActionResult:
    return get_desktop_service().create_folder(request.path)


@router.get("/desktop/list", response_model=ActionResult)
async def list_dir(path: str = "") -> ActionResult:
    return get_desktop_service().list_dir(path)


@router.post("/desktop/app/{name}", response_model=ActionResult)
async def open_app(name: str) -> ActionResult:
    return get_desktop_service().open_app(name)


@router.post("/desktop/screenshot", response_model=ActionResult)
async def screenshot() -> ActionResult:
    return get_desktop_service().screenshot()
