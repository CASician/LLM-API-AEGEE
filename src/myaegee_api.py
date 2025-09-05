import requests
from datetime import datetime, timedelta
from typing import Dict, Any, Tuple, List, Optional

BASE_URL = "https://my.aegee.eu/api/summeruniversity"

def _get_default_events_range() -> Tuple[str, str]:
    """
    Returns ("2018-01-01", "today-next-year") in format YYYY-MM-DD
    """
    starts = "2018-01-01"
    end_date = datetime.now() + timedelta(days=365)
    ends = end_date.strftime("%Y-%m-%d")
    
    return starts, ends

def _build_params(start_date: Optional[str] = None, end_date: Optional[str] = None, 
                ) -> Dict[str, Any]:
    """
    Build the parameters for the API query with specific dates.
    If there are no dates, it will use default
    """
    params = {}
    
    if start_date is None or end_date is None:
        earliest, latest = _get_default_events_range()
        if start_date is None:
            start_date = earliest
        if end_date is None:
            end_date = latest
    
    params["starts"] = start_date
    params["ends"] = end_date
    
    return params

def _fetch_events(start_date: Optional[str] = None, end_date: Optional[str] = None, 
                 ) -> Tuple[int, Dict[str, Any]]:
    """
    Call the MyAEGEE endpoint with specific dates. 
    Returns (status_code, payload_json).
    """
    params = _build_params( start_date=start_date, end_date=end_date )
    resp = requests.get(BASE_URL, params=params, timeout=15)
    payload = resp.json()
    return resp.status_code, payload

def get_events(city: Optional[str] = None, start_date: Optional[str] = None, 
               end_date: Optional[str] = None ) -> List[Dict[str, Any]]:
    """
    Returns events filtered by city and specific dates.
    If there are no dates, it will use default.
    """
    status, payload = _fetch_events( start_date=start_date, end_date=end_date )

    if status != 200 or not isinstance(payload, dict):
        return []

    events = payload.get("data", [])
    if not isinstance(events, list):
        return []

    if city:
        city_l = city.lower()
        filtered = []
        for e in events:
            locs = e.get("locations", [])
            names = []
            for loc in locs if isinstance(locs, list) else []:
                name = (loc or {}).get("name", "")
                if isinstance(name, str):
                    names.append(name.lower())
            if any(city_l in n for n in names):
                filtered.append(e)
        events = filtered

    return events
