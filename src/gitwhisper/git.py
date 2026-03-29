from __future__ import annotations

import subprocess
from typing import Optional


def get_staged_diff() -> Optional[str]:
    result = subprocess.run(
        ["git", "diff", "--cached"],
        capture_output=True,
        text=True,
        check=True,
    )
    return result.stdout.strip() or None
