from dash import html
import dash_bootstrap_components as dbc

def create_sidebar():
    """Create the navigation sidebar"""
    return html.Div([
        # Project information
        html.Div([
            html.H6("SAFI Professionals", className="text-primary mb-1"),
            html.P("Project Code: 7282025-172757", className="small text-muted mb-1"),
            html.P("Simon Vudiya Lirova", className="small text-muted mb-0"),
        ], className="project-info"),
        
        # Navigation menu
        dbc.Nav([
            dbc.NavLink(
                [
                    html.I(className="bi bi-house-door me-2"),
                    "Dashboard Overview"
                ],
                href="/",
                active="exact",
                className="nav-link"
            ),
            dbc.NavLink(
                [
                    html.I(className="bi bi-map me-2"),
                    "Geospatial Analysis"
                ],
                href="/geospatial",
                className="nav-link"
            ),
            dbc.NavLink(
                [
                    html.I(className="bi bi-cloud-sun me-2"),
                    "Weather Analytics"
                ],
                href="/weather",
                className="nav-link"
            ),
            dbc.NavLink(
                [
                    html.I(className="bi bi-bug me-2"),
                    "Disease Monitoring"
                ],
                href="/diseases",
                className="nav-link"
            ),
            dbc.NavLink(
                [
                    html.I(className="bi bi-bar-chart me-2"),
                    "Crop Production"
                ],
                href="/production",
                className="nav-link"
            ),
            dbc.NavLink(
                [
                    html.I(className="bi bi-download me-2"),
                    "Data Export"
                ],
                href="/export",
                className="nav-link"
            ),
            dbc.NavLink(
                [
                    html.I(className="bi bi-gear me-2"),
                    "Settings"
                ],
                href="/settings",
                className="nav-link"
            ),
        ], vertical=True, pills=True, className="flex-column"),
        
        # Data sources info
        html.Div([
            html.Hr(),
            html.H6("Data Sources", className="small text-uppercase text-muted mb-2"),
            html.Ul([
                html.Li("Kenya Open Data", className="small text-muted"),
                html.Li("FAOSTAT", className="small text-muted"),
                html.Li("NASA POWER", className="small text-muted"),
                html.Li("Open-Meteo", className="small text-muted"),
            ], className="list-unstyled small"),
        ], className="mt-4"),
    ])