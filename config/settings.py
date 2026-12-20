import os
import sys
from astropy.coordinates import EarthLocation
from astropy import units as u

# --- DİZİN VE YOL TANIMLARI ---
def resource_path(relative_path: str) -> str:
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

DEFAULT_DB_DIR = resource_path("projects")
if not os.path.exists(DEFAULT_DB_DIR):
    os.makedirs(DEFAULT_DB_DIR)

# --- KONUM VE OFFSET ---
LOCATION_NAME = "ANKARA UNIVERSITY KREIKEN OBSERVATORY"
LATITUDE = 39.8436 * u.deg
LONGITUDE = 32.7992 * u.deg
ELEVATION = 1256 * u.m
UTC_OFFSET = 3
OBSERVER_LOC = EarthLocation(lat=LATITUDE, lon=LONGITUDE, height=ELEVATION)

# --- RENKLER ---
COLOR_BG_MAIN = "#0F172A"
COLOR_CARD_BG = "#1E293B"
COLOR_INPUT_BG = "#0B1121"
COLOR_ACCENT = "#0EA5E9"
COLOR_DANGER = "#EF4444"
COLOR_SUCCESS = "#10B981"
COLOR_TEXT_MAIN = "#F8FAFC"
COLOR_TEXT_SEC = "#94A3B8"