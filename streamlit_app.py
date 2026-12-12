"""Streamlit wrapper for The Vansh 2.0 Experience.

The website itself lives in site/index.html. Edit text, photos and songs there
(see the "EDIT ME" block near the bottom of that file). This script only packs
the page and its local files into one document and shows it full screen.
"""
import base64
import hmac
import mimetypes
import re
from pathlib import Path

import streamlit as st

SITE = Path(__file__).parent / "site"

st.set_page_config(
    page_title="The Vansh 2.0 Experience",
    page_icon="🎂",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Hide Streamlit's own header and padding so only the gift is visible.
st.html(
    """
    <style>
      header[data-testid="stHeader"], [data-testid="stToolbar"],
      [data-testid="stDecoration"], [data-testid="stStatusWidget"],
      #MainMenu, footer { display: none !important; }
      html, body, .stApp { background: #f3e8d3; overflow: hidden; }
      [data-testid="stMainBlockContainer"] { padding: 0 !important; max-width: 100% !important; }
      [data-testid="stVerticalBlock"] { gap: 0 !important; }
      .stApp iframe {
        display: block; width: 100%; border: 0;
        height: 100vh !important; height: 100dvh !important;
      }
    </style>
    """
)


def require_passcode() -> None:
    """Ask for a passcode, but only if one is set in Streamlit secrets."""
    try:
        passcode = str(st.secrets.get("passcode", ""))
    except FileNotFoundError:  # no secrets file at all
        passcode = ""
    if not passcode or st.session_state.get("unlocked"):
        return

    _, middle, _ = st.columns([1, 2, 1])
    with middle:
        st.title("🎂 This one is private")
        with st.form("gate"):
            guess = st.text_input("Passcode", type="password")
            submitted = st.form_submit_button("Open")
        if submitted:
            if hmac.compare_digest(guess.strip().encode(), passcode.encode()):
                st.session_state.unlocked = True
                st.rerun()
            st.error("Not quite. Try again.")
    st.stop()


@st.cache_data(show_spinner="Wrapping your gift...")
def build_page(version: float) -> str:
    """Return index.html with every ./img and ./audio path turned into a data URI.

    `version` is the newest file timestamp, so the cache refreshes after edits.
    """
    html = (SITE / "index.html").read_text(encoding="utf-8")

    def inline(match: re.Match) -> str:
        quote, relative = match.group(1), match.group(2)
        path = SITE / relative
        if not path.is_file():
            raise FileNotFoundError(f"index.html refers to a missing file: site/{relative}")
        mime = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
        data = base64.b64encode(path.read_bytes()).decode("ascii")
        return f"{quote}data:{mime};base64,{data}{quote}"

    return re.sub(r"""(["'])\./((?:img|audio)/[^"']+)\1""", inline, html)


require_passcode()
latest = max(f.stat().st_mtime for f in SITE.rglob("*") if f.is_file())
st.iframe(build_page(latest), height=800)
