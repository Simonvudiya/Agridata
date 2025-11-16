from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
import logging

from app.database.connection import get_db
from app.database.models import CropProduction
from app.models.schemas import CropProductionResponse, CropProductionFilter

router = APIRouter()
logger = logging.getLogger(__name__)

@router.get("/production", response_model=List[CropProductionResponse])
async def get_crop_production(
    db: Session = Depends(get_db),
    region: Optional[str] = Query(None, description="Filter by region"),
    county: Optional[str] = Query(None, description="Filter by county"),
    crop_type: Optional[str] = Query(None, description="Filter by crop type"),
    year: Optional[int] = Query(None, description="Filter by year"),
    start_year: Optional[int] = Query(None, description="Start year for range"),
    end_year: Optional[int] = Query(None, description="End year for range"),
    limit: int = Query(100, le=1000)
):
    """
    Get crop production data with filtering options
    """
    try:
        query = db.query(CropProduction)
        
        # Apply filters
        if region:
            query = query.filter(CropProduction.region == region)
        if county:
            query = query.filter(CropProduction.county == county)
        if crop_type:
            query = query.filter(CropProduction.crop_type == crop_type)
        if year:
            query = query.filter(CropProduction.year == year)
        if start_year and end_year:
            query = query.filter(CropProduction.year.between(start_year, end_year))
        
        # Order and limit
        query = query.order_by(CropProduction.year.desc(), CropProduction.region)
        results = query.limit(limit).all()
        
        return results
        
    except Exception as e:
        logger.error(f"Error fetching crop production data: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

@router.get("/production/trends")
async def get_production_trends(
    db: Session = Depends(get_db),
    crop_type: str = Query(..., description="Crop type"),
    county: Optional[str] = Query(None, description="County filter"),
    years: int = Query(5, description="Number of years to include")
):
    """
    Get production trends for a specific crop
    """
    try:
        query = db.query(CropProduction).filter(CropProduction.crop_type == crop_type)
        
        if county:
            query = query.filter(CropProduction.county == county)
        
        # Get data for the last N years
        results = query.order_by(CropProduction.year.desc()).limit(years * 12).all()
        
        # Transform data for frontend
        trends_data = {
            "crop_type": crop_type,
            "county": county or "All",
            "years": [],
            "production": [],
            "yield_data": []
        }
        
        for record in sorted(results, key=lambda x: x.year):
            if record.year not in trends_data["years"]:
                trends_data["years"].append(record.year)
                trends_data["production"].append(record.production_tons or 0)
                trends_data["yield_data"].append(record.yield_tons_per_ha or 0)
        
        return trends_data
        
    except Exception as e:
        logger.error(f"Error fetching production trends: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

@router.get("/production/summary")
async def get_production_summary(
    db: Session = Depends(get_db),
    year: int = Query(2023, description="Year for summary")
):
    """
    Get production summary for a specific year
    """
    try:
        # Get total production by crop type
        query = """
        SELECT crop_type, 
               SUM(production_tons) as total_production,
               AVG(yield_tons_per_ha) as avg_yield,
               COUNT(*) as records_count
        FROM crop_production 
        WHERE year = :year 
        GROUP BY crop_type
        """
        
        result = db.execute(query, {"year": year})
        summary = result.fetchall()
        
        return {
            "year": year,
            "summary": [
                {
                    "crop_type": row[0],
                    "total_production": row[1],
                    "average_yield": row[2],
                    "records_count": row[3]
                }
                for row in summary
            ]
        }
        
    except Exception as e:
        logger.error(f"Error fetching production summary: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")