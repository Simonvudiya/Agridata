from dash import html
import dash_bootstrap_components as dbc

def create_header():
    """Create the navigation header"""
    return dbc.Navbar(
        [
            # Brand/logo
            dbc.NavbarBrand(
                [
                    html.Img(
                        src="/assets/logo.png",
                        height="30",
                        className="d-inline-block align-top me-2"
                    ),
                    "AgriData Insights"
                ],
                href="/",
                className="ms-2"
            ),
            
            # Navigation links
            dbc.Nav(
                [
                    dbc.NavLink("Dashboard", href="/", active="exact"),
                    dbc.NavLink("Data Explorer", href="/explorer"),
                    dbc.NavLink("Reports", href="/reports"),
                    dbc.NavLink("Documentation", href="/docs"),
                    dbc.NavLink("Account", href="/account"),
                ],
                navbar=True,
                className="ms-auto",
            ),
            
            # User info and controls
            dbc.Nav(
                [
                    dbc.NavItem(
                        dbc.Button(
                            "Export Data",
                            color="outline-light",
                            size="sm",
                            className="me-2"
                        )
                    ),
                    dbc.NavItem(
                        dbc.DropdownMenu(
                            label="Settings",
                            children=[
                                dbc.DropdownMenuItem("Profile", href="/profile"),
                                dbc.DropdownMenuItem("Preferences"),
                                dbc.DropdownMenuItem(divider=True),
                                dbc.DropdownMenuItem("Logout", href="/logout"),
                            ],
                            color="light",
                            size="sm",
                        )
                    ),
                ],
                navbar=True,
            ),
        ],
        color="primary",
        dark=True,
        sticky="top",
        className="ps-3 pe-3"
    )