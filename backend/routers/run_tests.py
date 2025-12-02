from fastapi import APIRouter
from services.test_runner import run_pytest_on_generated

router = APIRouter(prefix="/run-tests", tags=["RunTests"])


@router.post("")
async def run_generated_tests():
    return run_pytest_on_generated()
