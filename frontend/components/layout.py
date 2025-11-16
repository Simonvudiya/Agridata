from dash import html, dcc
import dash_bootstrap_components as dbc
from components.header import create_header
from components.sidebar import create_sidebar
from components.filters.filter_controls import create_filter_section

def create_main_layout():
    """Create the main layout of the dashboard"""
    return html.Div([
        # Navigation
        create_header(),
        
        # Main content area
        html.Div([
            # Sidebar
            html.Div([
                create_sidebar()
            ], className="col-md-3 col-lg-2 sidebar d-none d-md-block"),
            
            # Main content
            html.Div([
                # Dashboard Header
                create_dashboard_header(),
                
                # Filter Section
                create_filter_section(),
                
                # Key Metrics
                create_metrics_section(),
                
                # Charts and Maps
                create_visualization_section(),
                
                # Data Tables
                create_data_tables_section(),
                
            ], className="col-md-9 col-lg-10 ml-sm-auto px-4 py-4"),
            
        ], className="row"),
        
        # Store components for data
        dcc.Store(id='crop-production-data'),
        dcc.Store(id='weather-data'),
        dcc.Store(id='disease-data'),
        dcc.Store(id='spatial-data'),
        
        # Loading components
        dcc.Loading(
            id="loading-1",
            type="default",
            children=html.Div(id="loading-output-1")
        ),
        
    ])

def create_dashboard_header():
    """Create the dashboard header section"""
    return html.Div([
        html.Div([
            html.Div([
                html.Div([
                    html.H1("AgriData Insights Dashboard", className="mb-2"),
                    html.P("Interactive visualization platform for data-driven agricultural decision support", 
                          className="mb-0 opacity-75"),
                ], className="col-md-8"),
                
                html.Div([
                    dbc.ButtonGroup([
                        dbc.Button("Last 30 Days", color="light", size="sm"),
                        dbc.Button("Last 90 Days", color="light", size="sm", active=True),
                        dbc.Button("Year to Date", color="light", size="sm"),
                    ]),
                    html.Div([
                        dbc.Badge("SAFI Professionals", color="light", className="me-2"),
                        dbc.Badge("7282025-172757", color="light", className="me-2"),
                        dbc.Badge("Simon Vudiya Lirova", color="light"),
                    ], className="mt-2"),
                ], className="col-md-4 text-end"),
                
            ], className="row align-items-center"),
        ], className="dashboard-header"),
    ])

def create_metrics_section():
    """Create the key metrics section"""
    return html.Div([
        html.Div([
            html.Div([
                html.Div([
                    html.Div("4.2M", className="metric-value"),
                    html.Div("Tons of Maize Produced", className="metric-label"),
                    html.Div("+7.2% vs last year", className="metric-trend trend-positive"),
                ], className="metric-card"),
            ], className="col-md-3 col-6"),
            
            html.Div([
                html.Div([
                    html.Div("12.5%", className="metric-value"),
                    html.Div("Disease Incidence Rate", className="metric-label"),
                    html.Div("-2.1% vs last year", className="metric-trend trend-negative"),
                ], className="metric-card"),
            ], className="col-md-3 col-6"),
            
            html.Div([
                html.Div([
                    html.Div("2.3M", className="metric-value"),
                    html.Div("Hectares Under Cultivation", className="metric-label"),
                    html.Div("+3.8% vs last year", className="metric-trend trend-positive"),
                ], className="metric-card"),
            ], className="col-md-3 col-6"),
            
            html.Div([
                html.Div([
                    html.Div("+7.2%", className="metric-value"),
                    html.Div("Yield Increase YoY", className="metric-label"),
                    html.Div("5-year average: +4.1%", className="metric-trend trend-positive"),
                ], className="metric-card"),
            ], className="col-md-3 col-6"),
            
        ], className="row mb-4"),
    ])

def create_visualization_section():
    """Create the charts and maps section"""
    return html.Div([
        html.Div([
            # Choropleth Map
            html.Div([
                html.Div([
                    html.Div([
                        html.H5("National Crop Production Overview", className="card-title"),
                        html.Div(id="kenya-map-container", className="map-container"),
                    ], className="dashboard-card"),
                ], className="col-lg-8"),
                
                # Production by Crop Type
                html.Div([
                    html.Div([
                        html.H5("Production by Crop Type", className="card-title"),
                        dcc.Graph(id="crop-production-chart", config={'displayModeBar': False}),
                    ], className="dashboard-card"),
                ], className="col-lg-4"),
                
            ], className="row"),
            
            # Second Row of Charts
            html.Div([
                # Weather Patterns
                html.Div([
                    html.Div([
                        html.H5("Weather Patterns & Crop Correlation", className="card-title"),
                        dcc.Graph(id="weather-chart", config={'displayModeBar': False}),
                    ], className="dashboard-card"),
                ], className="col-lg-6"),
                
                # Disease Incidence
                html.Div([
                    html.Div([
                        html.H5("Disease Incidence Over Time", className="card-title"),
                        dcc.Graph(id="disease-chart", config={'displayModeBar': False}),
                    ], className="dashboard-card"),
                ], className="col-lg-6"),
                
            ], className="row mt-4"),
            
        ], id="visualization-section"),
    ])

def create_data_tables_section():
    """Create the data tables section"""
    return html.Div([
        html.Div([
            html.Div([
                html.Div([
                    html.Div([
                        html.H5("Regional Data Summary", className="card-title"),
                        html.Div([
                            dbc.Table(
                                id="regional-data-table",
                                bordered=True,
                                hover=True,
                                responsive=True,
                                className="data-table"
                            ),
                        ], className="table-responsive"),
                    ], className="dashboard-card"),
                ], className="col-12"),
            ], className="row mt-4"),
        ], id="data-tables-section"),
    ])