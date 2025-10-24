import streamlit as st
from pathlib import Path
import sys
import json

project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from core.router import Router
from core.state import init_state


def load_brand_config():
    config_path = project_root / "config" / "brand.json"
    if config_path.exists():
        with open(config_path, "r") as f:
            return json.load(f)
    return {}


def main():
    brand = load_brand_config()
    theme = brand.get("theme", {})

    st.set_page_config(
        page_title="vijisrini",
        page_icon="⚡",
        layout="wide",
        initial_sidebar_state="auto"
    )

    init_state()

    router = Router()
    router.render()


if __name__ == "__main__":
    main()
