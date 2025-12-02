import subprocess


def run_pytest_on_generated():
    """
    Run pytest on the generated tests directory.
    """
    cmd = ["pytest", "backend/tests/generated", "-q"]
    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            check=False,
        )
        return {
            "command": " ".join(cmd),
            "stdout": result.stdout,
            "stderr": result.stderr,
            "returncode": result.returncode,
        }
    except Exception as e:
        return {
            "command": " ".join(cmd),
            "stdout": "",
            "stderr": str(e),
            "returncode": -1,
        }
