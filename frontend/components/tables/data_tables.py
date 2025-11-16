from dash import html, dash_table
import pandas as pd

def create_regional_data_table(data=None):
    """Create regional data summary table"""
    if data is None:
        # Sample data for demonstration
        sample_data = [
            {
                'region': 'Central Province',
                'total_area_ha': 450200,
                'maize_production_tons': 1250000,
                'wheat_production_tons': 320000,
                'avg_rainfall_mm': 1200,
                'disease_incidence_percent': 8.2,
                'yield_tons_per_ha': 3.8
            },
            {
                'region': 'Eastern Province', 
                'total_area_ha': 380500,
                'maize_production_tons': 980000,
                'wheat_production_tons': 150000,
                'avg_rainfall_mm': 850,
                'disease_incidence_percent': 12.5,
                'yield_tons_per_ha': 2.9
            },
            {
                'region': 'Western Province',
                'total_area_ha': 520300, 
                'maize_production_tons': 1450000,
                'wheat_production_tons': 85000,
                'avg_rainfall_mm': 1450,
                'disease_incidence_percent': 15.3,
                'yield_tons_per_ha': 3.2
            },
            {
                'region': 'Nyanza Province',
                'total_area_ha': 410700,
                'maize_production_tons': 1100000, 
                'wheat_production_tons': 65000,
                'avg_rainfall_mm': 1350,
                'disease_incidence_percent': 11.8,
                'yield_tons_per_ha': 3.1
            },
            {
                'region': 'Rift Valley',
                'total_area_ha': 680900,
                'maize_production_tons': 1850000,
                'wheat_production_tons': 520000,
                'avg_rainfall_mm': 950,
                'disease_incidence_percent': 9.7, 
                'yield_tons_per_ha': 3.5
            }
        ]
        df = pd.DataFrame(sample_data)
    else:
        df = data
    
    # Format numbers for display
    formatted_data = []
    for row in df.to_dict('records'):
        formatted_row = {}
        for key, value in row.items():
            if 'tons' in key and isinstance(value, (int, float)):
                formatted_row[key] = f"{value:,.0f}"
            elif 'area' in key and isinstance(value, (int, float)):
                formatted_row[key] = f"{value:,.0f}"
            elif 'percent' in key and isinstance(value, (int, float)):
                formatted_row[key] = f"{value:.1f}%"
            elif 'yield' in key and isinstance(value, (int, float)):
                formatted_row[key] = f"{value:.1f}"
            elif 'rainfall' in key and isinstance(value, (int, float)):
                formatted_row[key] = f"{value:.0f}"
            else:
                formatted_row[key] = value
        formatted_data.append(formatted_row)
    
    columns = [
        {"name": "Region", "id": "region"},
        {"name": "Total Area (Ha)", "id": "total_area_ha"},
        {"name": "Maize Production (Tons)", "id": "maize_production_tons"},
        {"name": "Wheat Production (Tons)", "id": "wheat_production_tons"},
        {"name": "Avg Rainfall (mm)", "id": "avg_rainfall_mm"},
        {"name": "Disease Incidence (%)", "id": "disease_incidence_percent"},
        {"name": "Yield (Tons/Ha)", "id": "yield_tons_per_ha"}
    ]
    
    return dash_table.DataTable(
        data=formatted_data,
        columns=columns,
        style_cell={
            'textAlign': 'left',
            'padding': '8px',
            'fontSize': '14px',
            'fontFamily': 'Segoe UI, Tahoma, Geneva, Verdana, sans-serif'
        },
        style_header={
            'backgroundColor': '#e8f5e9',
            'color': '#2e7d32',
            'fontWeight': '600',
            'borderBottom': '2px solid #2e7d32'
        },
        style_data={
            'border': '1px solid #e0e0e0'
        },
        style_data_conditional=[
            {
                'if': {'row_index': 'odd'},
                'backgroundColor': '#f8f9fa'
            }
        ],
        page_size=10,
        sort_action="native",
        filter_action="native",
        style_table={'overflowX': 'auto'}
    )