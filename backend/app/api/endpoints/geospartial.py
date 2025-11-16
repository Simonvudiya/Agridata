from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
import logging

from app.database.connection import get_db
from app.database.models import SpatialData

router = APIRouter()
logger = logging.getLogger(__name__)

@router.get("/counties")
async def get_county_geometries(
    db: Session = Depends(get_db),
    county: Optional[str] = Query(None, description="Specific county")
):
    """
    Get county geometries for mapping
    """
    try:
        query = db.query(SpatialData)
        
        if county:
            query = query.filter(SpatialData.county_name == county)
            
        results = query.all()
        
        # Create GeoJSON feature collection
        features = []
        for result in results:
            feature = {
                "type": "Feature",
                "properties": {
                    "county_code": result.county_code,
                    "county_name": result.county_name,
                    "area_sq_km": result.area_sq_km,
                    "population": result.population,
                    "elevation_avg": result.elevation_avg,
                    "soil_type": result.soil_type
                },
                "geometry": result.geometry
            }
            features.append(feature)
        
        return {
            "type": "FeatureCollection",
            "features": features
        }
        
    except Exception as e:
        logger.error(f"Error fetching county geometries: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

@router.get("/production-map")
async def get_production_map_data(
    db: Session = Depends(get_db),
    year: int = Query(2023, description="Year"),
    crop_type: str = Query("maize", description="Crop type")
):
    """
    Get production data formatted for choropleth map
    """
    try:
        query = """
        SELECT 
            cp.county,
            cp.production_tons,
            cp.yield_tons_per_ha,
            sd.county_code,
            sd.geometry
        FROM crop_production cp
        LEFT JOIN spatial_data sd ON cp.county = sd.county_name
        WHERE cp.year = :year AND cp.crop_type = :crop_type
        """
        
        result = db.execute(query, {"year": year, "crop_type": crop_type})
        map_data = result.fetchall()
        
        # Create GeoJSON with production data
        features = []
        for row in map_data:
            if row[4]:  # Check if geometry exists
                feature = {
                    "type": "Feature",
                    "properties": {
                        "county": row[0],
                        "county_code": row[3],
                        "production_tons": row[1] or 0,
                        "yield_tons_per_ha": row[2] or 0
                    },
                    "geometry": row[4]
                }
                features.append(feature)
        
        return {
            "type": "FeatureCollection",
            "features": features,
            "metadata": {
                "year": year,
                "crop_type": crop_type,
                "total_counties": len(features)
            }
        }
        
    except Exception as e:
        logger.error(f"Error fetching production map data: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")