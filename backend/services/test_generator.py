from typing import List, Dict
from .ai_backend import CursorBackend
from .script_writer import write_test_script


def generate_selenium_tests(event_log: List[Dict]):
    backend = CursorBackend()

    scenario = backend.event_log_to_scenario(event_log)
    cursor_prompt = backend.build_cursor_prompt(scenario)
    test_code = backend.generate_selenium_test_code(scenario)

    test_file_path = write_test_script(test_code)

    return {
        "scenario": scenario,
        "cursor_prompt": cursor_prompt,
        "test_code": test_code,
        "test_file_path": test_file_path,
    }
