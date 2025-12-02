from fastapi import APIRouter
from pydantic import BaseModel

from services.event_parser import parse_stub_event_log
from services.test_generator import generate_selenium_tests

router = APIRouter(prefix="/generate", tags=["Generate"])


class GenerateRequest(BaseModel):
    path: str


@router.post("/from-upload")
async def generate_from_upload(req: GenerateRequest):
    # For POC: ignore the actual file & use a stubbed event log
    event_log = parse_stub_event_log(req.path)

    result = generate_selenium_tests(event_log)

    return {
        "event_log": event_log,
        "scenario": result["scenario"],
        "cursor_prompt": result["cursor_prompt"],
        "test_file_path": result["test_file_path"],
        "test_code": result["test_code"],
    }
