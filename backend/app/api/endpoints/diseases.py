from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
import logging

from app.database.connection import get_db
from app.database.models import DiseaseIncidence

router = APIRouter()
logger = logging.getLogger(__name__)

@router.get("/incidence")
async def get_disease_incidence(
    db: Session = Depends(get_db),
    county: Optional[str] = Query(None, description="Filter by county"),
    crop_type: Optional[str] = Query(None, description="Filter by crop type"),
    disease_name: Optional[str] = Query(None, description="Filter by disease name"),
    year: Optional[int] = Query(None, description="Filter by year"),
    limit: int = Query(100, le=1000)
):
    """
    Get disease incidence data with filtering options
    """
    try:
        query = db.query(DiseaseIncidence)
        
        if county:
            query = query.filter(DiseaseIncidence.county == county)
        if crop_type:
            query = query.filter(DiseaseIncidence.crop_type == crop_type)
        if disease_name:
            query = query.filter(DiseaseIncidence.disease_name == disease_name)
        if year:
            query = query.filter(DiseaseIncidence.year == year)
            
        results = query.order_by(DiseaseIncidence.year.desc(), DiseaseIncidence.month).limit(limit).all()
        
        return results
        
    except Exception as e:
        logger.error(f"Error fetching disease incidence data: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

@router.get("/hotspots")
async def get_disease_hotspots(
    db: Session = Depends(get_db),
    year: int = Query(2023, description="Year"),
    crop_type: Optional[str] = Query(None, description="Crop type filter")
):
    """
    Get disease hotspots for mapping
    """
    try:
        query = """
        SELECT 
            county,
            disease_name,
            AVG(incidence_rate) as avg_incidence,
            MAX(severity) as max_severity,
            COUNT(*) as reports_count
        FROM disease_incidence 
        WHERE year = :year
        """
        
        params = {"year": year}
        
        if crop_type:
            query += " AND crop_type = :crop_type"
            params["crop_type"] = crop_type
            
        query += " GROUP BY county, disease_name ORDER BY avg_incidence DESC"
        
        result = db.execute(query, params)
        hotspots = result.fetchall()
        
        return {
            "year": year,
            "crop_type": crop_type or "All",
            "hotspots": [
                {
                    "county": row[0],
                    "disease_name": row[1],
                    "avg_incidence": round(row[2], 2) if row[2] else 0,
                    "max_severity": row[3],
                    "reports_count": row[4]
                }
                for row in hotspots
            ]
        }
        
    except Exception as e:
        logger.error(f"Error fetching disease hotspots: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")