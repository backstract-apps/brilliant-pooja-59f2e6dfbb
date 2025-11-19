from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    role: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    role: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Sources(BaseModel):
    name: Optional[str]=None
    type: Optional[str]=None
    description: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadSources(BaseModel):
    name: Optional[str]=None
    type: Optional[str]=None
    description: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Campaigns(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    start_date: Optional[datetime.date]=None
    end_date: Optional[datetime.date]=None
    budget: Optional[float]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadCampaigns(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    start_date: Optional[datetime.date]=None
    end_date: Optional[datetime.date]=None
    budget: Optional[float]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Leads(BaseModel):
    assigned_to_user_id: Optional[int]=None
    source_id: Optional[int]=None
    campaign_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    company: Optional[str]=None
    status: Optional[str]=None
    priority: Optional[str]=None
    score: Optional[int]=None
    notes: Optional[str]=None
    is_deleted: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadLeads(BaseModel):
    assigned_to_user_id: Optional[int]=None
    source_id: Optional[int]=None
    campaign_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    company: Optional[str]=None
    status: Optional[str]=None
    priority: Optional[str]=None
    score: Optional[int]=None
    notes: Optional[str]=None
    is_deleted: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Interactions(BaseModel):
    lead_id: Optional[int]=None
    user_id: Optional[int]=None
    type: Optional[str]=None
    summary: Optional[str]=None
    outcome: Optional[str]=None
    interaction_date: Optional[Any]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadInteractions(BaseModel):
    lead_id: Optional[int]=None
    user_id: Optional[int]=None
    type: Optional[str]=None
    summary: Optional[str]=None
    outcome: Optional[str]=None
    interaction_date: Optional[Any]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostInteractions(BaseModel):
    lead_id: Optional[int]=None
    user_id: Optional[int]=None
    type: Optional[str]=None
    summary: Optional[str]=None
    outcome: Optional[str]=None
    interaction_date: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutSourcesId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    type: Optional[str]=None
    description: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    role: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostLeads(BaseModel):
    assigned_to_user_id: Optional[int]=None
    source_id: Optional[int]=None
    campaign_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    company: Optional[str]=None
    status: Optional[str]=None
    priority: Optional[str]=None
    score: Optional[int]=None
    notes: Optional[str]=None
    is_deleted: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutLeadsId(BaseModel):
    id: Optional[int]=None
    assigned_to_user_id: Optional[int]=None
    source_id: Optional[int]=None
    campaign_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    company: Optional[str]=None
    status: Optional[str]=None
    priority: Optional[str]=None
    score: Optional[int]=None
    notes: Optional[str]=None
    is_deleted: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutInteractionsId(BaseModel):
    id: Optional[int]=None
    lead_id: Optional[int]=None
    user_id: Optional[int]=None
    type: Optional[str]=None
    summary: Optional[str]=None
    outcome: Optional[str]=None
    interaction_date: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostSources(BaseModel):
    name: Optional[str]=None
    type: Optional[str]=None
    description: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    role: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostCampaigns(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    start_date: Optional[Any]=None
    end_date: Optional[Any]=None
    budget: Optional[Any]=None
    status: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutCampaignsId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    start_date: Optional[Any]=None
    end_date: Optional[Any]=None
    budget: Optional[Any]=None
    status: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSourcesIdQueryParams(BaseModel):
    """Query parameter validation for get_sources_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteInteractionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_interactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSourcesIdQueryParams(BaseModel):
    """Query parameter validation for delete_sources_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetLeadsIdQueryParams(BaseModel):
    """Query parameter validation for get_leads_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteLeadsIdQueryParams(BaseModel):
    """Query parameter validation for delete_leads_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetInteractionsIdQueryParams(BaseModel):
    """Query parameter validation for get_interactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCampaignsIdQueryParams(BaseModel):
    """Query parameter validation for get_campaigns_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCampaignsIdQueryParams(BaseModel):
    """Query parameter validation for delete_campaigns_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
