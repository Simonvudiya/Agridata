import pandas as pd
import numpy as np
from typing import Dict, List, Optional
import logging

logger = logging.getLogger(__name__)

class DataProcessor:
    """Data processing utilities for agricultural data"""
    
    @staticmethod
    def clean_crop_production_data(df: pd.DataFrame) -> pd.DataFrame:
        """
        Clean and validate crop production data
        """
        try:
            # Make a copy to avoid modifying original
            cleaned_df = df.copy()
            
            # Handle missing values
            numeric_columns = ['area_planted_ha', 'area_harvested_ha', 'production_tons', 'yield_tons_per_ha']
            for col in numeric_columns:
                if col in cleaned_df.columns:
                    cleaned_df[col] = pd.to_numeric(cleaned_df[col], errors='coerce')
                    # Fill missing values with 0 for production data
                    cleaned_df[col] = cleaned_df[col].fillna(0)
            
            # Validate data ranges
            if 'yield_tons_per_ha' in cleaned_df.columns:
                # Remove unrealistic yield values
                mask = (cleaned_df['yield_tons_per_ha'] > 0) & (cleaned_df['yield_tons_per_ha'] < 50)
                cleaned_df = cleaned_df[mask]
            
            # Standardize text columns
            text_columns = ['region', 'county', 'crop_type', 'season']
            for col in text_columns:
                if col in cleaned_df.columns:
                    cleaned_df[col] = cleaned_df[col].astype(str).str.strip().str.title()
            
            logger.info(f"Cleaned {len(cleaned_df)} records")
            return cleaned_df
            
        except Exception as e:
            logger.error(f"Error cleaning crop production data: {e}")
            raise
    
    @staticmethod
    def calculate_yield_trends(df: pd.DataFrame, crop_type: str, years: int = 5) -> Dict:
        """
        Calculate yield trends for a specific crop
        """
        try:
            crop_data = df[df['crop_type'] == crop_type].copy()
            
            if crop_data.empty:
                return {}
            
            # Get recent years
            recent_years = sorted(crop_data['year'].unique(), reverse=True)[:years]
            crop_data = crop_data[crop_data['year'].isin(recent_years)]
            
            # Calculate average yield by year
            yearly_yield = crop_data.groupby('year')['yield_tons_per_ha'].mean().reset_index()
            
            # Calculate trend
            if len(yearly_yield) > 1:
                x = yearly_yield['year'].values
                y = yearly_yield['yield_tons_per_ha'].values
                trend_coef = np.polyfit(x, y, 1)[0]  # Linear trend coefficient
            else:
                trend_coef = 0
            
            return {
                'crop_type': crop_type,
                'trend': trend_coef,
                'yearly_data': yearly_yield.to_dict('records'),
                'period_years': years
            }
            
        except Exception as e:
            logger.error(f"Error calculating yield trends: {e}")
            return {}
    
    @staticmethod
    def aggregate_by_region(df: pd.DataFrame, aggregation_level: str = 'region') -> pd.DataFrame:
        """
        Aggregate data by region or county
        """
        try:
            if aggregation_level not in ['region', 'county']:
                raise ValueError("Aggregation level must be 'region' or 'county'")
            
            aggregation_columns = {
                'area_planted_ha': 'sum',
                'area_harvested_ha': 'sum', 
                'production_tons': 'sum',
                'yield_tons_per_ha': 'mean',
                'rainfall_mm': 'mean'
            }
            
            # Only use columns that exist in the dataframe
            available_columns = {col: agg for col, agg in aggregation_columns.items() 
                               if col in df.columns}
            
            aggregated = df.groupby([aggregation_level, 'year', 'crop_type']).agg(available_columns).reset_index()
            
            return aggregated
            
        except Exception as e:
            logger.error(f"Error aggregating data: {e}")
            raise

    @staticmethod
    def detect_anomalies(df: pd.DataFrame, column: str, method: str = 'iqr') -> pd.DataFrame:
        """
        Detect anomalies in data using specified method
        """
        try:
            if column not in df.columns:
                raise ValueError(f"Column {column} not found in dataframe")
            
            data = df[column].dropna()
            
            if method == 'iqr':
                Q1 = data.quantile(0.25)
                Q3 = data.quantile(0.75)
                IQR = Q3 - Q1
                lower_bound = Q1 - 1.5 * IQR
                upper_bound = Q3 + 1.5 * IQR
                
                anomalies = df[(df[column] < lower_bound) | (df[column] > upper_bound)]
                
            elif method == 'zscore':
                z_scores = np.abs((data - data.mean()) / data.std())
                anomalies = df[z_scores > 3]
            
            else:
                raise ValueError("Method must be 'iqr' or 'zscore'")
            
            logger.info(f"Detected {len(anomalies)} anomalies in {column}")
            return anomalies
            
        except Exception as e:
            logger.error(f"Error detecting anomalies: {e}")
            return pd.DataFrame()