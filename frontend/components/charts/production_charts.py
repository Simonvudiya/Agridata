from dash import html, dcc, callback, Input, Output
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd

def create_production_chart(data=None):
    """Create crop production chart"""
    if data is None:
        # Sample data for initial display
        data = {
            'crop_type': ['Maize', 'Wheat', 'Rice', 'Sorghum', 'Millet', 'Beans'],
            'production_tons': [4200000, 850000, 320000, 280000, 180000, 450000],
            'percentage': [62, 12, 5, 4, 3, 7]
        }
        df = pd.DataFrame(data)
    else:
        df = data
    
    fig = px.pie(
        df, 
        values='production_tons', 
        names='crop_type',
        title='',
        color_discrete_sequence=px.colors.sequential.Greens
    )
    
    fig.update_traces(
        textposition='inside',
        textinfo='percent+label',
        hovertemplate='<b>%{label}</b><br>Production: %{value:,.0f} tons<br>Percentage: %{percent}'
    )
    
    fig.update_layout(
        margin=dict(t=30, b=0, l=0, r=0),
        showlegend=False,
        height=300
    )
    
    return fig

def create_yield_trend_chart(data=None):
    """Create yield trend chart"""
    if data is None:
        # Sample data
        years = [2018, 2019, 2020, 2021, 2022, 2023]
        maize_yield = [2.8, 3.1, 2.9, 3.4, 3.6, 3.8]
        wheat_yield = [1.9, 2.1, 2.0, 2.3, 2.4, 2.5]
        
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=years, y=maize_yield,
            mode='lines+markers',
            name='Maize',
            line=dict(color='#2e7d32', width=3)
        ))
        fig.add_trace(go.Scatter(
            x=years, y=wheat_yield,
            mode='lines+markers', 
            name='Wheat',
            line=dict(color='#4caf50', width=3)
        ))
    else:
        fig = data
    
    fig.update_layout(
        title='Yield Trends Over Time',
        xaxis_title='Year',
        yaxis_title='Yield (tons/hectare)',
        height=300,
        margin=dict(t=40, b=0, l=0, r=0),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1
        )
    )
    
    return fig