"""
Constants for the AgriData Insights Dashboard
"""

# Project Information
PROJECT_NAME = "AgriData Insights Dashboard"
PROJECT_CODE = "7282025-172757"
DEVELOPER = "Simon Vudiya Lirova"
ORGANIZATION = "SAFI Professionals"
VERSION = "1.0.0"

# API Configuration
API_BASE_URL = "http://localhost:8000/api/v1"
API_TIMEOUT = 30

# Data Configuration
DEFAULT_YEAR = 2023
DEFAULT_CROP = "maize"
DEFAULT_REGION = "all"

# Chart Colors
COLOR_SCHEME = {
    'primary': '#2e7d32',
    'secondary': '#4caf50', 
    'accent': '#8bc34a',
    'light': '#e8f5e9',
    'dark': '#1b5e20',
    'success': '#4caf50',
    'warning': '#ff9800',
    'error': '#f44336',
    'info': '#2196f3'
}

# Crop Types
CROP_TYPES = [
    'maize', 'wheat', 'rice', 'sorghum', 'millet', 'beans', 'potatoes',
    'coffee', 'tea', 'sugarcane', 'cotton', 'cashew', 'mango', 'banana'
]

# Regions
KENYA_REGIONS = [
    'central', 'eastern', 'western', 'nyanza', 'rift_valley', 
    'coast', 'north_eastern', 'nairobi'
]

# Seasons
SEASONS = {
    'long_rains': 'Long Rains (March-May)',
    'short_rains': 'Short Rains (October-December)',
    'dry_season': 'Dry Season'
}

# Disease Severity Levels
DISEASE_SEVERITY = {
    'low': 'Low',
    'medium': 'Medium', 
    'high': 'High',
    'critical': 'Critical'
}

# Map Configuration
MAP_CENTER = [-1.2921, 36.8219]  # Nairobi coordinates
MAP_ZOOM = 6
MAP_TILE_URL = 'https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png'

# External Data Sources
DATA_SOURCES = {
    'kenya_open_data': 'Kenya Open Data Portal',
    'faostat': 'FAOSTAT',
    'nasa_power': 'NASA POWER',
    'open_meteo': 'Open-Meteo',
    'gadm': 'GADM'
}