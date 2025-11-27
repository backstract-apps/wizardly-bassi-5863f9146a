from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Notes(BaseModel):
    title: Optional[str]=None
    content: Optional[str]=None
    is_archived: Optional[int]=None
    priority: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadNotes(BaseModel):
    title: Optional[str]=None
    content: Optional[str]=None
    is_archived: Optional[int]=None
    priority: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostNotes(BaseModel):
    title: Optional[str]=None
    content: Optional[str]=None
    is_archived: Optional[int]=None
    priority: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutNotesId(BaseModel):
    id: Optional[int]=None
    title: Optional[str]=None
    content: Optional[str]=None
    is_archived: Optional[int]=None
    priority: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetNotesIdQueryParams(BaseModel):
    """Query parameter validation for get_notes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteNotesIdQueryParams(BaseModel):
    """Query parameter validation for delete_notes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
