import requests
import pandas as pd
from typing import Dict, List, Optional
import logging
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)

class ExternalDataService:
    """Service for fetching data from external APIs"""
    
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'AgriData-Insights-Dashboard/1.0'
        })
    
    def fetch_kenya_open_data(self, dataset_id: str, limit: int = 1000) -> Optional[pd.DataFrame]:
        """
        Fetch data from Kenya Open Data portal
        """
        try:
            url = f"https://opendata.kenya.org/api/action/datastore_search"
            params = {
                'resource_id': dataset_id,
                'limit': limit
            }
            
            response = self.session.get(url, params=params, timeout=30)
            response.raise_for_status()
            
            data = response.json()
            if data.get('success'):
                records = data['result']['records']
                df = pd.DataFrame(records)
                logger.info(f"Fetched {len(df)} records from Kenya Open Data")
                return df
            else:
                logger.error("Failed to fetch data from Kenya Open Data")
                return None
                
        except Exception as e:
            logger.error(f"Error fetching Kenya Open Data: {e}")
            return None
    
    def fetch_nasa_power_data(self, latitude: float, longitude: float, 
                            start_date: str, end_date: str) -> Optional[Dict]:
        """
        Fetch weather data from NASA POWER API
        """
        try:
            url = "https://power.larc.nasa.gov/api/temporal/daily/point"
            params = {
                'parameters': 'T2M,PRECTOT,RH2M,ALLSKY_SFC_SW_DWN',
                'community': 'AG',
                'longitude': longitude,
                'latitude': latitude,
                'start': start_date,
                'end': end_date,
                'format': 'JSON'
            }
            
            response = self.session.get(url, params=params, timeout=30)
            response.raise_for_status()
            
            data = response.json()
            
            # Process the data
            processed_data = {
                'latitude': latitude,
                'longitude': longitude,
                'period': f"{start_date} to {end_date}",
                'weather_data': self._process_nasa_power_data(data)
            }
            
            logger.info(f"Fetched NASA POWER data for {latitude}, {longitude}")
            return processed_data
            
        except Exception as e:
            logger.error(f"Error fetching NASA POWER data: {e}")
            return None
    
    def _process_nasa_power_data(self, data: Dict) -> List[Dict]:
        """Process NASA POWER API response"""
        try:
            processed = []
            properties = data.get('properties', {})
            parameter_data = properties.get('parameter', {})
            
            # Get common dates
            dates = list(parameter_data.get('T2M', {}).keys())
            
            for date in dates:
                daily_data = {
                    'date': date,
                    'temperature_avg': parameter_data.get('T2M', {}).get(date),
                    'rainfall_mm': parameter_data.get('PRECTOT', {}).get(date),
                    'humidity_avg': parameter_data.get('RH2M', {}).get(date),
                    'solar_radiation': parameter_data.get('ALLSKY_SFC_SW_DWN', {}).get(date)
                }
                processed.append(daily_data)
            
            return processed
            
        except Exception as e:
            logger.error(f"Error processing NASA POWER data: {e}")
            return []
    
    def fetch_open_meteo_data(self, latitude: float, longitude: float,
                            start_date: str, end_date: str) -> Optional[Dict]:
        """
        Fetch weather data from Open-Meteo API
        """
        try:
            url = "https://api.open-meteo.com/v1/forecast"
            params = {
                'latitude': latitude,
                'longitude': longitude,
                'start_date': start_date,
                'end_date': end_date,
                'daily': 'temperature_2m_max,temperature_2m_min,precipitation_sum',
                'timezone': 'Africa/Nairobi'
            }
            
            response = self.session.get(url, params=params, timeout=30)
            response.raise_for_status()
            
            data = response.json()
            
            processed_data = {
                'latitude': latitude,
                'longitude': longitude,
                'period': f"{start_date} to {end_date}",
                'weather_data': self._process_open_meteo_data(data)
            }
            
            logger.info(f"Fetched Open-Meteo data for {latitude}, {longitude}")
            return processed_data
            
        except Exception as e:
            logger.error(f"Error fetching Open-Meteo data: {e}")
            return None
    
    def _process_open_meteo_data(self, data: Dict) -> List[Dict]:
        """Process Open-Meteo API response"""
        try:
            processed = []
            daily_data = data.get('daily', {})
            dates = daily_data.get('time', [])
            
            for i, date in enumerate(dates):
                daily_record = {
                    'date': date,
                    'temperature_max': daily_data.get('temperature_2m_max', [])[i],
                    'temperature_min': daily_data.get('temperature_2m_min', [])[i],
                    'rainfall_mm': daily_data.get('precipitation_sum', [])[i]
                }
                processed.append(daily_record)
            
            return processed
            
        except Exception as e:
            logger.error(f"Error processing Open-Meteo data: {e}")
            return []