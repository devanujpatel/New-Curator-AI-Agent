"""
Performance tracking and analytics for function execution times.
"""

import json
import os
import time
from datetime import datetime
from functools import wraps
from typing import Any, Callable, Dict, Optional


ANALYTICS_FILE = "analytics_performance.json"


class PerformanceTracker:
    """Tracks and logs function performance metrics."""
    
    def __init__(self, analytics_file: str = ANALYTICS_FILE):
        """Initialize the performance tracker.
        
        Args:
            analytics_file: Path to JSON file storing analytics data
        """
        self.analytics_file = analytics_file
        self._ensure_file_exists()
    
    def _ensure_file_exists(self):
        """Create analytics file if it doesn't exist."""
        if not os.path.exists(self.analytics_file):
            with open(self.analytics_file, 'w') as f:
                json.dump({}, f)
    
    def _load_analytics(self) -> Dict:
        """Load analytics data from JSON file."""
        try:
            with open(self.analytics_file, 'r') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return {}
    
    def _save_analytics(self, data: Dict):
        """Save analytics data to JSON file."""
        with open(self.analytics_file, 'w') as f:
            json.dump(data, f, indent=2)
    
    def log_function_call(
        self,
        function_name: str,
        execution_time: float,
        metadata: Optional[Dict[str, Any]] = None
    ):
        """Log a function call with its execution time and metadata.
        
        Args:
            function_name: Name of the function that was called
            execution_time: Time taken in seconds
            metadata: Additional context (e.g., number of articles processed)
        """
        analytics = self._load_analytics()
        
        if function_name not in analytics:
            analytics[function_name] = {
                "total_runs": 0,
                "total_time": 0.0,
                "average_time": 0.0,
                "min_time": float('inf'),
                "max_time": 0.0,
                "last_run": None,
                "last_metadata": None,
                "all_runs": []  # Store individual run times for analysis
            }
        
        func_data = analytics[function_name]
        
        # Update statistics
        func_data["total_runs"] += 1
        func_data["total_time"] += execution_time
        func_data["average_time"] = func_data["total_time"] / func_data["total_runs"]
        func_data["min_time"] = min(func_data["min_time"], execution_time)
        func_data["max_time"] = max(func_data["max_time"], execution_time)
        func_data["last_run"] = datetime.now().isoformat()
        func_data["last_metadata"] = metadata or {}
        
        # Store individual run (keep last 100 runs for detailed analysis)
        func_data["all_runs"].append({
            "time": execution_time,
            "timestamp": datetime.now().isoformat(),
            "metadata": metadata or {}
        })
        if len(func_data["all_runs"]) > 100:
            func_data["all_runs"] = func_data["all_runs"][-100:]
        
        self._save_analytics(analytics)
        
        # Also log to console for immediate feedback
        metadata_str = ""
        if metadata:
            metadata_str = f" | {', '.join(f'{k}={v}' for k, v in metadata.items())}"
        print(f"[ANALYTICS] {function_name}: {execution_time:.3f}s{metadata_str}")
    
    def get_stats(self, function_name: Optional[str] = None) -> Dict:
        """Get performance statistics.
        
        Args:
            function_name: Specific function name, or None for all functions
            
        Returns:
            Dictionary with performance statistics
        """
        analytics = self._load_analytics()
        if function_name:
            return analytics.get(function_name, {})
        return analytics


# Global tracker instance
_tracker = PerformanceTracker()


def track_performance(
    function_name: Optional[str] = None,
    metadata_extractor: Optional[Callable[[Any], Dict[str, Any]]] = None
):
    """Decorator to track function performance.
    
    Args:
        function_name: Custom name for the function (defaults to function.__name__)
        metadata_extractor: Function that extracts metadata from function result
        
    Example:
        @track_performance()
        def my_function():
            return {"count": 5}
        
        @track_performance(metadata_extractor=lambda result: {"articles": len(result)})
        def fetch_articles():
            return [1, 2, 3]
    """
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args, **kwargs):
            name = function_name or func.__name__
            start_time = time.time()
            
            try:
                result = func(*args, **kwargs)
                execution_time = time.time() - start_time
                
                # Extract metadata if extractor provided
                metadata = None
                if metadata_extractor:
                    try:
                        metadata = metadata_extractor(result)
                    except Exception as e:
                        print(f"[ANALYTICS WARN] Failed to extract metadata: {e}")
                
                _tracker.log_function_call(name, execution_time, metadata)
                
                return result
            except Exception as e:
                execution_time = time.time() - start_time
                _tracker.log_function_call(
                    name,
                    execution_time,
                    {"error": str(e), "status": "failed"}
                )
                raise
        
        return wrapper
    return decorator


def track_function_call(
    function_name: str,
    execution_time: float,
    metadata: Optional[Dict[str, Any]] = None
):
    """Manually log a function call (for cases where decorator isn't suitable).
    
    Args:
        function_name: Name of the function
        execution_time: Time taken in seconds
        metadata: Additional context
    """
    _tracker.log_function_call(function_name, execution_time, metadata)


def get_performance_stats(function_name: Optional[str] = None) -> Dict:
    """Get performance statistics.
    
    Args:
        function_name: Specific function name, or None for all functions
        
    Returns:
        Dictionary with performance statistics
    """
    return _tracker.get_stats(function_name)
