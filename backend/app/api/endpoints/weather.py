from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
import logging

from app.database.connection import get_db
from app.database.models import WeatherData

router = APIRouter()
logger = logging.getLogger(__name__)

@router.get("/data")
async def get_weather_data(
    db: Session = Depends(get_db),
    county: Optional[str] = Query(None, description="Filter by county"),
    start_date: Optional[str] = Query(None, description="Start date (YYYY-MM-DD)"),
    end_date: Optional[str] = Query(None, description="End date (YYYY-MM-DD)"),
    limit: int = Query(100, le=1000)
):
    """
    Get weather data with filtering options
    """
    try:
        query = db.query(WeatherData)
        
        if county:
            query = query.filter(WeatherData.county == county)
        if start_date:
            query = query.filter(WeatherData.date >= start_date)
        if end_date:
            query = query.filter(WeatherData.date <= end_date)
            
        results = query.order_by(WeatherData.date.desc()).limit(limit).all()
        
        return results
        
    except Exception as e:
        logger.error(f"Error fetching weather data: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

@router.get("/summary")
async def get_weather_summary(
    db: Session = Depends(get_db),
    county: str = Query(..., description="County name"),
    year: int = Query(2023, description="Year")
):
    """
    Get weather summary for a specific county and year
    """
    try:
        # Calculate monthly averages
        query = """
        SELECT 
            EXTRACT(MONTH FROM date) as month,
            AVG(temperature_avg) as avg_temp,
            AVG(rainfall_mm) as avg_rainfall,
            AVG(humidity_avg) as avg_humidity
        FROM weather_data 
        WHERE county = :county AND EXTRACT(YEAR FROM date) = :year
        GROUP BY EXTRACT(MONTH FROM date)
        ORDER BY month
        """
        
        result = db.execute(query, {"county": county, "year": year})
        monthly_data = result.fetchall()
        
        return {
            "county": county,
            "year": year,
            "monthly_data": [
                {
                    "month": int(row[0]),
                    "avg_temperature": round(row[1], 2) if row[1] else None,
                    "avg_rainfall": round(row[2], 2) if row[2] else None,
                    "avg_humidity": round(row[3], 2) if row[3] else None
                }
                for row in monthly_data
            ]
        }
        
    except Exception as e:
        logger.error(f"Error fetching weather summary: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")