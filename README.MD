# AgriData Insights Dashboard

An interactive visualization platform for data-driven agricultural decision support.

## Project Details
- **Unique Registration Code**: 7282025-172757
- **Developer**: Simon Vudiya Lirova
- **Organization**: SAFI Professionals

## Features
- Interactive national overview with choropleth maps
- Geospatial mapping of disease hotspots and yield potential
- Weather and climate analytics
- Disease and crop monitoring
- On-demand reporting and data export

## Technology Stack
- **Backend**: FastAPI (Python)
- **Frontend**: Plotly Dash
- **Database**: PostgreSQL with PostGIS
- **Data Processing**: Pandas, GeoPandas

## Quick Start

### Prerequisites
- Python 3.9+
- PostgreSQL 12+
- Redis (for caching)

### Installation
1. Clone the repository
2. Install dependencies: `pip install -r requirements.txt`
3. Set up environment variables (copy .env.example to .env)
4. Initialize database: `python scripts/setup/init_database.py`
5. Run the application: `docker-compose up`

## Documentation
- [API Documentation](/docs/api-documentation.md)
- [User Guide](/docs/user-guide.md)
- [Deployment Guide](/docs/deployment-guide.md)

## License
Proprietary - SAFI Professionals