"""
Vega-Lite Chart Generator
"""

def make_bar_chart(data, x, y, title="Bar Chart"):
    """
    Generate a Vega-Lite bar chart specification
    
    Args:
        data: list of dicts - data to visualize
        x: str - x-axis field name
        y: str - y-axis field name
        title: str - chart title
        
    Returns:
        dict - Vega-Lite specification
    """
    
    spec = {
        "$schema": "https://vega.github.io/schema/vega-lite/v5.json",
        "description": f"A bar chart showing {title}",
        "title": {
            "text": title,
            "fontSize": 20,
            "font": "sans-serif",
            "fontWeight": 700,
            "anchor": "middle"
        },
        "data": {
            "values": data
        },
        "mark": {
            "type": "bar",
            "tooltip": True,
            "color": "#667eea"
        },
        "encoding": {
            "x": {
                "field": x,
                "type": "nominal" if isinstance(data[0][x], str) else "ordinal",
                "axis": {
                    "labelAngle": 0,
                    "labelFontSize": 14,
                    "titleFontSize": 16,
                    "title": x.replace("_", " ").title()
                }
            },
            "y": {
                "field": y,
                "type": "quantitative",
                "axis": {
                    "labelFontSize": 14,
                    "titleFontSize": 16,
                    "title": y.replace("_", " ").title(),
                    "grid": True
                }
            },
            "tooltip": [
                {
                    "field": x,
                    "type": "nominal" if isinstance(data[0][x], str) else "ordinal",
                    "title": x.replace("_", " ").title()
                },
                {
                    "field": y,
                    "type": "quantitative",
                    "title": y.replace("_", " ").title()
                }
            ]
        },
        "width": "container",  # Use container width
        "height": 500,         # Fixed height
        "autosize": {
            "type": "fit",
            "contains": "padding"
        },
        "config": {
            "view": {
                "stroke": "transparent"
            },
            "axis": {
                "labelFontSize": 14,
                "titleFontSize": 16
            }
        }
    }
    
    return spec


def make_line_chart(data, x, y, title="Line Chart"):
    """
    Generate a Vega-Lite line chart specification
    
    Args:
        data: list of dicts - data to visualize
        x: str - x-axis field name
        y: str - y-axis field name
        title: str - chart title
        
    Returns:
        dict - Vega-Lite specification
    """
    
    spec = {
        "$schema": "https://vega.github.io/schema/vega-lite/v5.json",
        "description": f"A line chart showing {title}",
        "title": {
            "text": title,
            "fontSize": 20,
            "font": "sans-serif",
            "fontWeight": 700
        },
        "data": {
            "values": data
        },
        "mark": {
            "type": "line",
            "point": True,
            "tooltip": True,
            "color": "#764ba2"
        },
        "encoding": {
            "x": {
                "field": x,
                "type": "ordinal",
                "axis": {
                    "labelAngle": 0,
                    "labelFontSize": 14,
                    "titleFontSize": 16,
                    "title": x.replace("_", " ").title()
                }
            },
            "y": {
                "field": y,
                "type": "quantitative",
                "axis": {
                    "labelFontSize": 14,
                    "titleFontSize": 16,
                    "title": y.replace("_", " ").title(),
                    "grid": True
                }
            }
        },
        "width": "container",
        "height": 500,
        "autosize": {
            "type": "fit",
            "contains": "padding"
        }
    }
    
    return spec