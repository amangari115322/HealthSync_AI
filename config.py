import os
from dotenv import load_dotenv

load_dotenv()


def _get_setting(key: str, default: str = "") -> str:
    """Read configuration from environment variables first, then Streamlit secrets."""
    val = os.getenv(key, "")
    if val:
        return val
    try:
        import streamlit as st
        return str(st.secrets.get(key, default))
    except Exception:
        return default


APP_NAME = "HealthSync AI"
APP_VERSION = "1.0.0"

AI_API_KEY = _get_setting("AI_API_KEY", "")
AI_API_URL = _get_setting("AI_API_URL", "")
AI_MODEL = _get_setting("AI_MODEL", "")

DATABASE_NAME = "healthsync.db"