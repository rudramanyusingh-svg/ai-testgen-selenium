from typing import List, Dict


def parse_stub_event_log(path: str) -> List[Dict]:
    """
    POC stub: regardless of the uploaded file, return a canonical
    "user logs in successfully" event log that we then convert
    into Selenium tests.

    Later, you can plug in:
    - Video parsing + CV/OCR
    - Playwright trace parsing
    - Network events, etc.
    """
    return [
        {"action": "navigate", "url": "https://app.example.com/login"},
        {"action": "type", "selector": "input[name='email']", "value": "user@example.com"},
        {"action": "type", "selector": "input[name='password']", "value": "password123"},
        {"action": "click", "selector": "button[type='submit']"},
        {"action": "assert_text", "value": "Dashboard"},
    ]
