from dash import html, dcc, callback, Input, Output
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd

def create_weather_chart(data=None):
    """Create weather patterns chart"""
    if data is None:
        # Sample data for demonstration
        months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 
                 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
        
        temperature = [25, 26, 25, 24, 23, 22, 21, 22, 23, 24, 24, 24]
        rainfall = [50, 45, 90, 200, 180, 50, 40, 45, 70, 120, 150, 80]
        
        # Create figure with secondary y-axis
        fig = make_subplots(specs=[[{"secondary_y": True}]])
        
        # Add temperature line
        fig.add_trace(
            go.Scatter(
                x=months, y=temperature,
                name="Avg Temperature (°C)",
                line=dict(color='#ff6b35', width=3),
                mode='lines+markers'
            ),
            secondary_y=False,
        )
        
        # Add rainfall bars
        fig.add_trace(
            go.Bar(
                x=months, y=rainfall,
                name="Rainfall (mm)",
                marker_color='#4a90e2',
                opacity=0.7
            ),
            secondary_y=True,
        )
        
    else:
        fig = data
    
    # Update layout
    fig.update_layout(
        title='',
        height=300,
        margin=dict(t=30, b=0, l=0, r=0),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1
        )
    )
    
    # Update y-axes titles
    fig.update_yaxes(title_text="Temperature (°C)", secondary_y=False)
    fig.update_yaxes(title_text="Rainfall (mm)", secondary_y=True)
    
    return fig

def create_climate_correlation_chart(data=None):
    """Create climate and yield correlation chart"""
    if data is None:
        # Sample correlation data
        rainfall = [800, 950, 1100, 1250, 1000, 850, 900, 1150, 1300, 1050]
        yield_data = [2.5, 3.0, 3.4, 3.8, 3.2, 2.8, 3.1, 3.6, 3.9, 3.3]
        
        fig = go.Figure()
        
        fig.add_trace(go.Scatter(
            x=rainfall, y=yield_data,
            mode='markers',
            marker=dict(
                size=12,
                color=yield_data,
                colorscale='Greens',
                showscale=True,
                colorbar=dict(title="Yield (t/ha)")
            ),
            hovertemplate='<b>Rainfall</b>: %{x} mm<br><b>Yield</b>: %{y} t/ha<extra></extra>'
        ))
        
        # Add trendline
        z = np.polyfit(rainfall, yield_data, 1)
        p = np.poly1d(z)
        fig.add_trace(go.Scatter(
            x=rainfall, y=p(rainfall),
            mode='lines',
            line=dict(color='red', width=2, dash='dash'),
            name='Trend'
        ))
        
    else:
        fig = data
    
    fig.update_layout(
        title='Rainfall vs Crop Yield Correlation',
        xaxis_title='Rainfall (mm)',
        yaxis_title='Yield (tons/hectare)',
        height=300,
        margin=dict(t=40, b=0, l=0, r=0)
    )
    
    return fig