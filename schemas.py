from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class RateLimits(BaseModel):
    ip_address: Optional[str]=None
    request_timestamps: Optional[str]=None
    last_updated_dt: Optional[Any]=None


class ReadRateLimits(BaseModel):
    ip_address: Optional[str]=None
    request_timestamps: Optional[str]=None
    last_updated_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class TranscriptionJobs(BaseModel):
    client_user_id: Optional[str]=None
    original_filename: Optional[str]=None
    transcription_text: Optional[str]=None
    word_count: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadTranscriptionJobs(BaseModel):
    client_user_id: Optional[str]=None
    original_filename: Optional[str]=None
    transcription_text: Optional[str]=None
    word_count: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostTranscriptionJobs(BaseModel):
    client_user_id: Optional[str]=None
    original_filename: Optional[str]=None
    transcription_text: Optional[str]=None
    word_count: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTranscriptionJobsId(BaseModel):
    id: Union[int, float] = Field(...)
    client_user_id: Optional[str]=None
    original_filename: Optional[str]=None
    transcription_text: Optional[str]=None
    word_count: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostRateLimits(BaseModel):
    ip_address: Optional[str]=None
    request_timestamps: Optional[str]=None
    last_updated_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutRateLimitsId(BaseModel):
    id: Union[int, float] = Field(...)
    ip_address: Optional[str]=None
    request_timestamps: Optional[str]=None
    last_updated_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetTranscriptionJobsIdQueryParams(BaseModel):
    """Query parameter validation for get_transcription_jobs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRateLimitsIdQueryParams(BaseModel):
    """Query parameter validation for get_rate_limits_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRateLimitsIdQueryParams(BaseModel):
    """Query parameter validation for delete_rate_limits_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTranscriptionJobsIdQueryParams(BaseModel):
    """Query parameter validation for delete_transcription_jobs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
