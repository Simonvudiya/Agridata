import dash
from dash import html, dcc, callback, Input, Output
import dash_bootstrap_components as dbc
from components.layout import create_layout
from components.sidebar import create_sidebar
from components.header import create_header

# Initialize the Dash app
app = dash.Dash(
    __name__,
    external_stylesheets=[dbc.themes.BOOTSTRAP],
    meta_tags=[{"name": "viewport", "content": "width=device-width, initial-scale=1"}]
)

app.title = "AgriData Insights Dashboard"

# Set the app layout
app.layout = create_layout()

# Import callbacks
from components.charts.production_charts import register_production_callbacks
from components.charts.weather_charts import register_weather_callbacks
from components.charts.disease_charts import register_disease_callbacks

# Register all callbacks
register_production_callbacks(app)
register_weather_callbacks(app)
register_disease_callbacks(app)

if __name__ == "__main__":
    app.run_server(debug=True, host="0.0.0.0", port=8050)