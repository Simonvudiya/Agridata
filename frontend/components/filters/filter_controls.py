from dash import html, dcc
import dash_bootstrap_components as dbc

def create_filter_section():
    """Create the filter controls section"""
    return html.Div([
        dbc.Card([
            dbc.CardBody([
                html.Div([
                    # Region filter
                    html.Div([
                        html.Label("Select Region", className="form-label"),
                        dcc.Dropdown(
                            id="region-filter",
                            options=[
                                {'label': 'All Regions', 'value': 'all'},
                                {'label': 'Central Province', 'value': 'central'},
                                {'label': 'Eastern Province', 'value': 'eastern'},
                                {'label': 'Western Province', 'value': 'western'},
                                {'label': 'Nyanza Province', 'value': 'nyanza'},
                                {'label': 'Rift Valley', 'value': 'rift_valley'},
                                {'label': 'Coast Province', 'value': 'coast'},
                                {'label': 'North Eastern', 'value': 'north_eastern'},
                            ],
                            value='all',
                            clearable=False,
                            className="form-select"
                        ),
                    ], className="col-md-3"),
                    
                    # Crop type filter
                    html.Div([
                        html.Label("Select Crop", className="form-label"),
                        dcc.Dropdown(
                            id="crop-filter",
                            options=[
                                {'label': 'All Crops', 'value': 'all'},
                                {'label': 'Maize', 'value': 'maize'},
                                {'label': 'Wheat', 'value': 'wheat'},
                                {'label': 'Rice', 'value': 'rice'},
                                {'label': 'Sorghum', 'value': 'sorghum'},
                                {'label': 'Millet', 'value': 'millet'},
                                {'label': 'Beans', 'value': 'beans'},
                                {'label': 'Potatoes', 'value': 'potatoes'},
                            ],
                            value='all',
                            clearable=False,
                            className="form-select"
                        ),
                    ], className="col-md-3"),
                    
                    # Time period filter
                    html.Div([
                        html.Label("Time Period", className="form-label"),
                        dcc.Dropdown(
                            id="time-filter",
                            options=[
                                {'label': 'Last 12 Months', 'value': '12_months'},
                                {'label': 'Last 6 Months', 'value': '6_months'},
                                {'label': 'Last 3 Months', 'value': '3_months'},
                                {'label': 'Current Year', 'value': 'current_year'},
                                {'label': 'Last 5 Years', 'value': '5_years'},
                                {'label': 'Custom Range', 'value': 'custom'},
                            ],
                            value='12_months',
                            clearable=False,
                            className="form-select"
                        ),
                    ], className="col-md-3"),
                    
                    # Data type filter
                    html.Div([
                        html.Label("Data Type", className="form-label"),
                        dcc.Dropdown(
                            id="data-type-filter",
                            options=[
                                {'label': 'Production Data', 'value': 'production'},
                                {'label': 'Disease Incidence', 'value': 'disease'},
                                {'label': 'Weather Data', 'value': 'weather'},
                                {'label': 'Soil Data', 'value': 'soil'},
                                {'label': 'Market Prices', 'value': 'prices'},
                            ],
                            value='production',
                            clearable=False,
                            className="form-select"
                        ),
                    ], className="col-md-3"),
                    
                ], className="row g-3"),
                
                # Advanced filters (collapsible)
                html.Div([
                    dbc.Button(
                        "Advanced Filters",
                        id="advanced-filters-toggle",
                        color="link",
                        className="text-decoration-none p-0"
                    ),
                    dbc.Collapse([
                        html.Div([
                            html.Div([
                                html.Label("Year Range", className="form-label"),
                                dcc.RangeSlider(
                                    id="year-range-slider",
                                    min=2018,
                                    max=2023,
                                    step=1,
                                    value=[2020, 2023],
                                    marks={
                                        2018: '2018',
                                        2019: '2019', 
                                        2020: '2020',
                                        2021: '2021',
                                        2022: '2022',
                                        2023: '2023'
                                    },
                                    tooltip={"placement": "bottom", "always_visible": True}
                                ),
                            ], className="col-md-6"),
                            
                            html.Div([
                                html.Label("Season", className="form-label"),
                                dbc.RadioItems(
                                    id="season-filter",
                                    options=[
                                        {"label": "All Seasons", "value": "all"},
                                        {"label": "Long Rains", "value": "long_rains"},
                                        {"label": "Short Rains", "value": "short_rains"},
                                    ],
                                    value="all",
                                    inline=True,
                                ),
                            ], className="col-md-6"),
                            
                        ], className="row g-3 mt-2"),
                    ], id="advanced-filters", is_open=False),
                ], className="mt-3"),
                
            ]),
        ], className="filter-section"),
    ])