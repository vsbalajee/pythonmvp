#!/usr/bin/env python3

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from db.migrations import apply_migrations


if __name__ == "__main__":
    print("Applying database migrations...")
    try:
        apply_migrations()
        print("Migrations applied successfully!")
    except Exception as e:
        print(f"Migration failed: {e}")
        sys.exit(1)
