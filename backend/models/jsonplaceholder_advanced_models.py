from pydantic import BaseModel, ConfigDict, Field
from typing import List, Optional

class CommentItem(BaseModel):
    """Схема комментария к посту"""
    model_config = ConfigDict(extra="ignore")
    postId: int
    id: int
    name: str
    email: str
    body: str

class TodoItem(BaseModel):
    """Схема задачи (Todo)"""
    model_config = ConfigDict(extra="ignore")
    userId: int
    id: int
    title: str
    completed: bool

class AlbumItem(BaseModel):
    """Схема фотоальбома"""
    model_config = ConfigDict(extra="ignore")
    userId: int
    id: int
    title: str

class PhotoItem(BaseModel):
    """Схема фотографии в альбоме"""
    model_config = ConfigDict(extra="ignore")
    albumId: int
    id: int
    title: str
    url: str
    thumbnailUrl: str

class CreatePostPayload(BaseModel):
    """Схема данных для создания поста"""
    model_config = ConfigDict(extra="ignore")
    title: str
    body: str
    userId: int

class PostResponse(CreatePostPayload):
    """Схема ответа созданного поста"""
    id: int
