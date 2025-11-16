from dash import html, dcc, callback, Input, Output
import dash_leaflet as dl
import json

def create_kenya_map(data=None):
    """Create Kenya choropleth map"""
    # This would typically load GeoJSON data for Kenya counties
    # For now, we'll create a simple map with markers
    
    # Nairobi coordinates as center
    nairobi_center = [-1.2921, 36.8219]
    
    # Sample markers for major agricultural counties
    markers = [
        {
            'position': [-1.2921, 36.8219],
            'tooltip': 'Nairobi<br>Maize Production: 450,000 tons',
            'color': 'green'
        },
        {
            'position': [-0.1022, 34.7617], 
            'tooltip': 'Kisumu<br>Rice Production: 320,000 tons',
            'color': 'blue'
        },
        {
            'position': [0.5270, 35.2692],
            'tooltip': 'Eldoret<br>Wheat Production: 580,000 tons', 
            'color': 'orange'
        },
        {
            'position': [-0.3031, 36.0800],
            'tooltip': 'Nakuru<br>Maize Production: 620,000 tons',
            'color': 'green'
        },
        {
            'position': [-1.0161, 37.1110],
            'tooltip': 'Machakos<br>Disease Incidence: 12.5%',
            'color': 'red'
        }
    ]
    
    # Create map
    map_children = [
        dl.TileLayer(url='https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png'),
        dl.ScaleControl(imperial=False)
    ]
    
    # Add markers
    for marker in markers:
        map_children.append(
            dl.CircleMarker(
                center=marker['position'],
                radius=8,
                color=marker['color'],
                fillColor=marker['color'],
                fillOpacity=0.6,
                children=[dl.Tooltip(marker['tooltip'])]
            )
        )
    
    return dl.Map(
        center=nairobi_center,
        zoom=6,
        children=map_children,
        style={'width': '100%', 'height': '400px'}
    )

def create_disease_hotspot_map(data=None):
    """Create disease hotspot map"""
    # Similar to above but focused on disease incidence
    nairobi_center = [-1.2921, 36.8219]
    
    # Sample disease hotspots
    hotspots = [
        {
            'position': [-1.0161, 37.1110],  # Machakos
            'tooltip': 'Machakos County<br>Maize Lethal Necrosis: 18%<br>High Severity',
            'color': 'red',
            'radius': 12
        },
        {
            'position': [0.5270, 35.2692],  # Eldoret
            'tooltip': 'Uasin Gishu County<br>Wheat Rust: 22%<br>Medium Severity', 
            'color': 'orange',
            'radius': 10
        },
        {
            'position': [-0.6776, 34.7796],  # Homa Bay
            'tooltip': 'Homa Bay County<br>Rice Blast: 15%<br>Low Severity',
            'color': 'yellow',
            'radius': 8
        }
    ]
    
    map_children = [
        dl.TileLayer(url='https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png'),
        dl.ScaleControl(imperial=False)
    ]
    
    for hotspot in hotspots:
        map_children.append(
            dl.CircleMarker(
                center=hotspot['position'],
                radius=hotspot['radius'],
                color=hotspot['color'],
                fillColor=hotspot['color'],
                fillOpacity=0.7,
                children=[dl.Tooltip(hotspot['tooltip'])]
            )
        )
    
    return dl.Map(
        center=nairobi_center,
        zoom=7,
        children=map_children,
        style={'width': '100%', 'height': '400px'}
    )