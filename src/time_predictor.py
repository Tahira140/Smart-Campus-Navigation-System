"""
Smart Campus Navigation System - Time Predictor (ML Module)
Simple regression model to estimate travel time based on distance
"""

import os
import json
from typing import Optional


class TimePredictor:
    """Estimates travel time from distance using simple linear model"""
    
    def __init__(self, data_file: str = "data/travel_data.json"):
        self.data_file = data_file
        self.model_params = None
        self.load_or_create_model()
    
    def load_or_create_model(self):
        """Load saved model or create default"""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r') as f:
                    data = json.load(f)
                    self.model_params = data.get('model', {'slope': 0.5, 'intercept': 10})
            except:
                self._create_default_model()
        else:
            self._create_default_model()
    
    def _create_default_model(self):
        """Create default linear model: time = 0.5 * distance + 10"""
        self.model_params = {
            'slope': 0.5,      # minutes per meter (~0.5 min per 100m)
            'intercept': 10    # base time in minutes
        }
    
    def predict_time(self, distance: float) -> float:
        """
        Predict travel time (minutes) from distance (meters)
        time = slope * distance + intercept
        """
        if self.model_params is None:
            self._create_default_model()
        
        slope = self.model_params.get('slope', 0.5)
        intercept = self.model_params.get('intercept', 10)
        
        # Simple linear model
        time_minutes = slope * distance + intercept
        return max(1.0, time_minutes)  # Minimum 1 minute
    
    def update_model(self, distance: float, actual_time: float):
        """Update model with user feedback (optional learning)"""
        try:
            with open(self.data_file, 'r') as f:
                data = json.load(f)
            
            if 'samples' not in data:
                data['samples'] = []
            
            data['samples'].append({'distance': distance, 'time': actual_time})
            
            # Simple online update: average ratio
            if len(data['samples']) > 0:
                avg_ratio = sum(s['time'] / max(s['distance'], 1) for s in data['samples']) / len(data['samples'])
                data['model'] = {'slope': avg_ratio, 'intercept': 5}
                self.model_params = data['model']
            
            with open(self.data_file, 'w') as f:
                json.dump(data, f, indent=2)
        except:
            pass  # Silently fail; prediction still works with default


def get_time_estimate(distance: float) -> str:
    """
    Convenience function: estimate time for a given distance
    Returns formatted string (e.g., "12.5 minutes")
    """
    try:
        predictor = TimePredictor()
        minutes = predictor.predict_time(distance)
        return f"{minutes:.1f} minutes"
    except:
        return "N/A"  # Fallback if module fails
