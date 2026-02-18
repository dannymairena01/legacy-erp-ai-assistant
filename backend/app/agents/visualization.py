"""Visualization engine for generating chart configurations."""

import logging
from typing import List, Dict, Any

logger = logging.getLogger(__name__)

class VisualizationEngine:
    """Generates visualization configurations from data."""
    
    async def generate(self, data: List[Dict[str, Any]], chart_type: str = "auto") -> Dict[str, Any]:
        """
        Generate a chart configuration for the frontend.
        
        Args:
            data: The dataset to visualize
            chart_type: Preferred chart type ("auto", "bar", "line", "pie")
            
        Returns:
            ChartJS/Recharts configuration object
        """
        if not data:
            return {}

        logger.info(f"Generating {chart_type} chart for {len(data)} rows")

        # Basic type inference
        keys = list(data[0].keys())
        
        # Identify numeric and label columns
        label_key = None
        value_keys = []
        
        for key in keys:
            sample_val = data[0][key]
            if isinstance(sample_val, (int, float)):
                value_keys.append(key)
            elif isinstance(sample_val, str) and not label_key:
                label_key = key # Assume first string is label
        
        if not label_key:
             label_key = keys[0] # Fallback
             
        if not value_keys:
             # No numeric data to chart
             return {"type": "table", "data": data}

        # Auto-detect chart type
        if chart_type == "auto":
            if len(data) <= 10 and len(value_keys) == 1:
                chart_type = "bar"
            elif "date" in label_key.lower() or "time" in label_key.lower():
                chart_type = "line"
            elif len(data) <= 5 and len(value_keys) == 1:
                chart_type = "pie"
            else:
                chart_type = "bar"

        # Format for Recharts (Frontend expects this structure)
        # The frontend ChartRenderer expects: { type: 'bar', data: [...], xKey: 'name', yKeys: ['value'] }
        
        config = {
            "type": chart_type,
            "data": data,
            "config": {
                "xKey": label_key,
                "yKeys": value_keys,
                "title": f"{chart_type.title()} Chart of {', '.join(value_keys)} by {label_key}",
            }
        }
        
        logger.info(f"Generated config: {config['config']}")
        return config
