from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime

# User Schemas
class UserBase(BaseModel):
    email: EmailStr
    full_name: str
    organization: Optional[str] = None

class UserCreate(UserBase):
    password: str

class UserResponse(UserBase):
    id: int
    is_active: bool
    created_at: datetime
    
    class Config:
        from_attributes = True

# Authentication Schemas
class Token(BaseModel):
    access_token: str
    token_type: str
    expires_in: int

class TokenData(BaseModel):
    email: Optional[str] = None

# Agriculture Schemas
class CropProductionBase(BaseModel):
    region: str
    county: str
    crop_type: str
    year: int
    season: Optional[str] = None
    area_planted_ha: Optional[float] = None
    area_harvested_ha: Optional[float] = None
    production_tons: Optional[float] = None
    yield_tons_per_ha: Optional[float] = None
    rainfall_mm: Optional[float] = None
    temperature_avg: Optional[float] = None

class CropProductionResponse(CropProductionBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

class CropProductionFilter(BaseModel):
    region: Optional[str] = None
    county: Optional[str] = None
    crop_type: Optional[str] = None
    year: Optional[int] = None
    start_year: Optional[int] = None
    end_year: Optional[int] = None

# Weather Schemas
class WeatherDataBase(BaseModel):
    station_id: str
    station_name: str
    county: str
    date: datetime
    temperature_max: Optional[float] = None
    temperature_min: Optional[float] = None
    temperature_avg: Optional[float] = None
    rainfall_mm: Optional[float] = None
    humidity_avg: Optional[float] = None
    solar_radiation: Optional[float] = None
    wind_speed: Optional[float] = None

class WeatherDataResponse(WeatherDataBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

# Disease Schemas
class DiseaseIncidenceBase(BaseModel):
    region: str
    county: str
    crop_type: str
    disease_name: str
    year: int
    month: Optional[int] = None
    incidence_rate: Optional[float] = None
    severity: Optional[str] = None
    area_affected_ha: Optional[float] = None
    reported_cases: Optional[int] = None

class DiseaseIncidenceResponse(DiseaseIncidenceBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

# Geospatial Schemas
class SpatialDataBase(BaseModel):
    county_code: str
    county_name: str
    geometry: Optional[str] = None
    area_sq_km: Optional[float] = None
    population: Optional[int] = None
    elevation_avg: Optional[float] = None
    soil_type: Optional[str] = None

class SpatialDataResponse(SpatialDataBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

# API Response Schemas
class APIResponse(BaseModel):
    success: bool
    message: str
    data: Optional[dict] = None

class PaginatedResponse(BaseModel):
    page: int
    page_size: int
    total_items: int
    total_pages: int
    items: List[dict]