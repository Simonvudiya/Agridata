import requests
import pandas as pd
import logging
from typing import Dict, List, Optional

logger = logging.getLogger(__name__)

class DataLoader:
    """Utility class for loading data from backend API"""
    
    def __init__(self, base_url: str = "http://localhost:8000/api/v1"):
        self.base_url = base_url
        self.session = requests.Session()
    
    def load_crop_production_data(self, filters: Optional[Dict] = None) -> Optional[pd.DataFrame]:
        """Load crop production data from backend"""
        try:
            url = f"{self.base_url}/agriculture/production"
            params = filters or {}
            
            response = self.session.get(url, params=params, timeout=30)
            response.raise_for_status()
            
            data = response.json()
            df = pd.DataFrame(data)
            
            logger.info(f"Loaded {len(df)} crop production records")
            return df
            
        except Exception as e:
            logger.error(f"Error loading crop production data: {e}")
            return None
    
    def load_weather_data(self, filters: Optional[Dict] = None) -> Optional[pd.DataFrame]:
        """Load weather data from backend"""
        try:
            url = f"{self.base_url}/weather/data"
            params = filters or {}
            
            response = self.session.get(url, params=params, timeout=30)
            response.raise_for_status()
            
            data = response.json()
            df = pd.DataFrame(data)
            
            logger.info(f"Loaded {len(df)} weather records")
            return df
            
        except Exception as e:
            logger.error(f"Error loading weather data: {e}")
            return None
    
    def load_disease_data(self, filters: Optional[Dict] = None) -> Optional[pd.DataFrame]:
        """Load disease incidence data from backend"""
        try:
            url = f"{self.base_url}/diseases/incidence"
            params = filters or {}
            
            response = self.session.get(url, params=params, timeout=30)
            response.raise_for_status()
            
            data = response.json()
            df = pd.DataFrame(data)
            
            logger.info(f"Loaded {len(df)} disease incidence records")
            return df
            
        except Exception as e:
            logger.error(f"Error loading disease data: {e}")
            return None
    
    def load_spatial_data(self) -> Optional[Dict]:
        """Load spatial/geographic data from backend"""
        try:
            url = f"{self.base_url}/geospatial/counties"
            
            response = self.session.get(url, timeout=30)
            response.raise_for_status()
            
            data = response.json()
            
            logger.info(f"Loaded spatial data for {len(data.get('features', []))} counties")
            return data
            
        except Exception as e:
            logger.error(f"Error loading spatial data: {e}")
            return None
    
    def load_production_summary(self, year: int = 2023) -> Optional[Dict]:
        """Load production summary data"""
        try:
            url = f"{self.base_url}/agriculture/production/summary"
            params = {'year': year}
            
            response = self.session.get(url, params=params, timeout=30)
            response.raise_for_status()
            
            data = response.json()
            return data
            
        except Exception as e:
            logger.error(f"Error loading production summary: {e}")
            return None
    
    def load_disease_hotspots(self, year: int = 2023, crop_type: Optional[str] = None) -> Optional[Dict]:
        """Load disease hotspots data"""
        try:
            url = f"{self.base_url}/diseases/hotspots"
            params = {'year': year}
            if crop_type:
                params['crop_type'] = crop_type
            
            response = self.session.get(url, params=params, timeout=30)
            response.raise_for_status()
            
            data = response.json()
            return data
            
        except Exception as e:
            logger.error(f"Error loading disease hotspots: {e}")
            return None