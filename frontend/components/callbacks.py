from dash import callback, Input, Output, State
import logging
from components.charts.production_charts import create_production_chart, create_yield_trend_chart
from components.charts.weather_charts import create_weather_chart, create_climate_correlation_chart
from components.charts.disease_charts import create_disease_chart, create_disease_heatmap
from components.charts.map_visualizations import create_kenya_map, create_disease_hotspot_map
from components.tables.data_tables import create_regional_data_table

logger = logging.getLogger(__name__)

def register_callbacks(app):
    """Register all Dash callbacks"""
    
    @app.callback(
        Output("crop-production-chart", "figure"),
        Input("crop-filter", "value"),
        Input("region-filter", "value"),
        Input("time-filter", "value")
    )
    def update_production_chart(crop_filter, region_filter, time_filter):
        """Update crop production chart based on filters"""
        logger.info(f"Updating production chart with filters: crop={crop_filter}, region={region_filter}, time={time_filter}")
        return create_production_chart()
    
    @app.callback(
        Output("weather-chart", "figure"),
        Input("region-filter", "value"),
        Input("time-filter", "value")
    )
    def update_weather_chart(region_filter, time_filter):
        """Update weather chart based on filters"""
        logger.info(f"Updating weather chart with filters: region={region_filter}, time={time_filter}")
        return create_weather_chart()
    
    @app.callback(
        Output("disease-chart", "figure"),
        Input("crop-filter", "value"),
        Input("region-filter", "value"), 
        Input("time-filter", "value")
    )
    def update_disease_chart(crop_filter, region_filter, time_filter):
        """Update disease chart based on filters"""
        logger.info(f"Updating disease chart with filters: crop={crop_filter}, region={region_filter}, time={time_filter}")
        return create_disease_chart()
    
    @app.callback(
        Output("kenya-map-container", "children"),
        Input("crop-filter", "value"),
        Input("data-type-filter", "value")
    )
    def update_kenya_map(crop_filter, data_type):
        """Update Kenya map based on filters"""
        logger.info(f"Updating Kenya map with filters: crop={crop_filter}, data_type={data_type}")
        
        if data_type == 'disease':
            return create_disease_hotspot_map()
        else:
            return create_kenya_map()
    
    @app.callback(
        Output("regional-data-table", "children"),
        Input("region-filter", "value"),
        Input("crop-filter", "value")
    )
    def update_data_table(region_filter, crop_filter):
        """Update data table based on filters"""
        logger.info(f"Updating data table with filters: region={region_filter}, crop={crop_filter}")
        return create_regional_data_table()
    
    @app.callback(
        Output("advanced-filters", "is_open"),
        Input("advanced-filters-toggle", "n_clicks"),
        State("advanced-filters", "is_open"),
    )
    def toggle_advanced_filters(n, is_open):
        """Toggle advanced filters section"""
        if n:
            return not is_open
        return is_open
    
    # Add more callbacks as needed for interactive features
    
    logger.info("All callbacks registered successfully")