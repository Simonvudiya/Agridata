from dash import html, dcc, callback, Input, Output
import plotly.graph_objects as go
import pandas as pd

def create_disease_chart(data=None):
    """Create disease incidence chart"""
    if data is None:
        # Sample disease data
        years = [2018, 2019, 2020, 2021, 2022, 2023]
        
        maize_lethal_necrotic = [15, 18, 22, 16, 12, 10]
        wheat_rust = [8, 10, 14, 12, 9, 7]
        rice_blast = [5, 7, 12, 10, 8, 6]
        
        fig = go.Figure()
        
        fig.add_trace(go.Scatter(
            x=years, y=maize_lethal_necrotic,
            mode='lines+markers',
            name='Maize Lethal Necrosis',
            line=dict(color='#d32f2f', width=3)
        ))
        
        fig.add_trace(go.Scatter(
            x=years, y=wheat_rust,
            mode='lines+markers',
            name='Wheat Rust', 
            line=dict(color='#f57c00', width=3)
        ))
        
        fig.add_trace(go.Scatter(
            x=years, y=rice_blast,
            mode='lines+markers',
            name='Rice Blast',
            line=dict(color='#7b1fa2', width=3)
        ))
        
    else:
        fig = data
    
    fig.update_layout(
        title='',
        xaxis_title='Year',
        yaxis_title='Incidence Rate (%)',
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
    
    return fig

def create_disease_heatmap(data=None):
    """Create disease heatmap by county"""
    if data is None:
        # Sample heatmap data
        counties = ['Nairobi', 'Kiambu', 'Nakuru', 'Uasin Gishu', 'Kisumu', 'Machakos']
        diseases = ['MLN', 'Wheat Rust', 'Maize Streak', 'Bean Anthracnose']
        
        # Incidence rates
        incidence = [
            [12, 5, 8, 3],
            [18, 2, 12, 4], 
            [8, 15, 6, 2],
            [5, 22, 4, 1],
            [10, 3, 9, 6],
            [14, 8, 11, 5]
        ]
        
        fig = go.Figure(data=go.Heatmap(
            z=incidence,
            x=diseases,
            y=counties,
            colorscale='Reds',
            hoverongaps=False,
            hovertemplate='<b>County</b>: %{y}<br><b>Disease</b>: %{x}<br><b>Incidence</b>: %{z}%<extra></extra>'
        ))
        
    else:
        fig = data
    
    fig.update_layout(
        title='Disease Incidence by County',
        height=400,
        margin=dict(t=40, b=0, l=0, r=0)
    )
    
    return fig