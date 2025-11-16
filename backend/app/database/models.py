from sqlalchemy import Column, Integer, String, Float, DateTime, Text, Boolean, ForeignKey
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.database.connection import Base
import datetime

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, index=True, nullable=False)
    full_name = Column(String(255), nullable=False)
    organization = Column(String(255))
    hashed_password = Column(String(255), nullable=False)
    is_active = Column(Boolean, default=True)
    is_superuser = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

class CropProduction(Base):
    __tablename__ = "crop_production"
    
    id = Column(Integer, primary_key=True, index=True)
    region = Column(String(100), nullable=False)
    county = Column(String(100), nullable=False)
    crop_type = Column(String(50), nullable=False)
    year = Column(Integer, nullable=False)
    season = Column(String(20))  # long_rains, short_rains
    area_planted_ha = Column(Float)  # hectares
    area_harvested_ha = Column(Float)  # hectares
    production_tons = Column(Float)  # metric tons
    yield_tons_per_ha = Column(Float)  # tons per hectare
    rainfall_mm = Column(Float)  # seasonal rainfall
    temperature_avg = Column(Float)  # average temperature
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Index for common queries
    __table_args__ = (
        {'postgresql_partition_by': 'RANGE (year)'},
    )

class DiseaseIncidence(Base):
    __tablename__ = "disease_incidence"
    
    id = Column(Integer, primary_key=True, index=True)
    region = Column(String(100), nullable=False)
    county = Column(String(100), nullable=False)
    crop_type = Column(String(50), nullable=False)
    disease_name = Column(String(100), nullable=False)
    year = Column(Integer, nullable=False)
    month = Column(Integer)
    incidence_rate = Column(Float)  # percentage
    severity = Column(String(20))  # low, medium, high
    area_affected_ha = Column(Float)  # hectares affected
    reported_cases = Column(Integer)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class WeatherData(Base):
    __tablename__ = "weather_data"
    
    id = Column(Integer, primary_key=True, index=True)
    station_id = Column(String(50), nullable=False)
    station_name = Column(String(100), nullable=False)
    county = Column(String(100), nullable=False)
    date = Column(DateTime, nullable=False)
    temperature_max = Column(Float)  # °C
    temperature_min = Column(Float)  # °C
    temperature_avg = Column(Float)  # °C
    rainfall_mm = Column(Float)  # mm
    humidity_avg = Column(Float)  # percentage
    solar_radiation = Column(Float)  # MJ/m²
    wind_speed = Column(Float)  # m/s
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class SpatialData(Base):
    __tablename__ = "spatial_data"
    
    id = Column(Integer, primary_key=True, index=True)
    county_code = Column(String(10), unique=True, nullable=False)
    county_name = Column(String(100), nullable=False)
    geometry = Column(Text)  # GeoJSON geometry
    area_sq_km = Column(Float)
    population = Column(Integer)
    elevation_avg = Column(Float)
    soil_type = Column(String(50))
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class DataSource(Base):
    __tablename__ = "data_sources"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    description = Column(Text)
    api_endpoint = Column(String(255))
    last_updated = Column(DateTime(timezone=True))
    update_frequency = Column(String(20))  # daily, weekly, monthly
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())