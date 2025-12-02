import os
import uuid

GENERATED_DIR = "backend/tests/generated"
os.makedirs(GENERATED_DIR, exist_ok=True)


def write_test_script(code: str) -> str:
    file_id = uuid.uuid4().hex
    path = os.path.join(GENERATED_DIR, f"test_generated_{file_id}.py")
    with open(path, "w") as f:
        f.write(code)
    return path
