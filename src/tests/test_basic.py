from src.myaegee_api import fetch_events, get_events

# https://my.aegee.eu/api/events?
# limit=30&
# offset=0&
# season=2025&
# starts=2025-08-21

def test_events_api_success_and_count():
    status, payload = fetch_events()

    assert status == 200, f"Status code inatteso: {status}"
    assert payload.get("success") is True, f"Success è {payload.get('success')}"

    data = payload.get("data")
    print(f" Ricevuti {len(data)} eventi")

def test_get_events_structure_minimal():
    """
    Verifica che get_events ritorni una lista e che gli elementi abbiano campi chiave.
    (Se la lista è vuota, il test non fallisce: dipende dal periodo/filtri.)
    """
    events = get_events(months=2, limit=10)
    assert isinstance(events, list)
    if events:
        e = events[0]
        assert "id" in e
        assert "name" in e
        assert "starts" in e
        assert "ends" in e
        assert "locations" in e

# TODO dagli anche una data di inizio
