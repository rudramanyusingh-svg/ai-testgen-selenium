from typing import List, Dict


class CursorBackend:
    """
    Conceptual backend AI that:
    - Interprets event logs into a scenario
    - Generates a Cursor-ready prompt
    - Generates baseline Selenium test code via templates

    Cursor itself runs in your IDE, so we don't call it via HTTP.
    Instead, we prepare good prompts & structure that Cursor can use.
    """

    def event_log_to_scenario(self, event_log: List[Dict]) -> Dict:
        """
        Convert low-level events into a higher-level scenario description.
        For now this is a simple mapper; you can upgrade it with LLM logic.
        """
        steps = []
        for e in event_log:
            action = e.get("action")
            if action == "navigate":
                steps.append(f"Navigate to {e['url']}")
            elif action == "type":
                steps.append(f"Type '{e['value']}' into {e['selector']}")
            elif action == "click":
                steps.append(f"Click on element {e['selector']}")
            elif action == "assert_text":
                steps.append(f"Verify that page contains text '{e['value']}'")

        scenario = {
            "name": "User logs in successfully",
            "preconditions": ["User has a valid account"],
            "steps": steps,
            "expected_result": "User sees the Dashboard page.",
        }
        return scenario

    def build_cursor_prompt(self, scenario: Dict) -> str:
        """
        Build a rich prompt for Cursor. You can paste this into Cursor
        along with your repo open, and ask it to enhance/refactor tests.
        """
        lines = [
            "You are an expert QA and test automation engineer.",
            "Interpret the following scenario and improve or extend the Selenium tests.",
            "",
            "SCENARIO JSON:",
            "```json",
            # We avoid importing json to keep it minimal; but you can.
            str(scenario),
            "```",
            "",
            "Requirements:",
            "- Use Python + Selenium.",
            "- Use pytest as the test runner.",
            "- Use the 'driver' fixture defined in tests/conftest.py.",
            "- Add assertions for URLs, key texts, and page state.",
            "- Follow good naming and structure.",
        ]
        return "\n".join(lines)

    def generate_selenium_test_code(self, scenario: Dict) -> str:
        """
        Generate a basic Selenium + pytest test module as a starting point.
        Cursor can then refactor/expand this further inside your IDE.
        """
        steps_python = []
        for s in scenario["steps"]:
            if s.startswith("Navigate to "):
                url = s.replace("Navigate to ", "").strip()
                steps_python.append(f"    driver.get('{url}')")
            elif s.startswith("Type '"):
                # Very naive parsing for POC
                # e.g. "Type 'user@example.com' into input[name='email']"
                try:
                    prefix, rest = s.split(" into ")
                    value = prefix.split("Type '", 1)[1].rsplit("'", 1)[0]
                    selector = rest
                    steps_python.append(f"    driver.find_element('css selector', \"{selector}\").send_keys('{value}')")
                except Exception:
                    steps_python.append(f"    # TODO: {s}")
            elif s.startswith("Click on element "):
                selector = s.replace("Click on element ", "").strip()
                steps_python.append(f"    driver.find_element('css selector', \"{selector}\").click()")
            elif s.startswith("Verify that page contains text '"):
                try:
                    value = s.split("Verify that page contains text '", 1)[1].rsplit("'", 1)[0]
                    steps_python.append("    body_text = driver.page_source")
                    steps_python.append(f"    assert '{value}' in body_text")
                except Exception:
                    steps_python.append(f"    # TODO: {s}")

        steps_code = "\n".join(steps_python) or "    pass"

        test_code = f'''import pytest


@pytest.mark.selenium
def test_login_happy_path(driver):
{steps_code}
'''
        return test_code
