"""
Unified engine configuration loader.
=====================================
Selects a therapy-area topic via the BIBLIO_TOPIC environment variable
(default: "cxl") and exposes its settings as the module-level `config` that
every engine module imports. Per-topic settings live in topics/<slug>.py;
shared defaults and per-topic data paths are set here.

Add a new therapy area by dropping a ~20-line file in topics/ — see README.
"""
import importlib
import os
import pathlib

# ── Select topic ──────────────────────────────────────────────────────────────
BIBLIO_TOPIC = os.environ.get("BIBLIO_TOPIC", "cxl").strip()
try:
    _t = importlib.import_module(f"topics.{BIBLIO_TOPIC}")
except ModuleNotFoundError as e:
    raise SystemExit(
        f"[config] Unknown topic '{BIBLIO_TOPIC}'. "
        f"Available: {[p.stem for p in (pathlib.Path(__file__).parent/'topics').glob('*.py') if p.stem!='__init__']}"
    ) from e

# ── Copy the topic's UPPER_CASE settings into this namespace ───────────────────
for _k in dir(_t):
    if _k.isupper():
        globals()[_k] = getattr(_t, _k)

# ── Shared defaults (identical across topics) ─────────────────────────────────
NCBI_API_KEY = os.environ.get("NCBI_API_KEY", "")
BATCH_SIZE = 200
REQUEST_DELAY = 0.15
MAX_RETRIES = 3
DISAMBIGUATION_CO_AUTHOR_THRESHOLD = 2
FETCH_CITATIONS = True
CITATION_BATCH_DELAY = 0.5
FIGURE_FORMAT = os.environ.get("BIBLIO_FIGFMT", "pdf")
START_YEAR = ALL_TIME_START                      # noqa: F821 (from topic)
PROJECT_VERSION = getattr(_t, "PROJECT_VERSION", "3.0.0")
PORT = int(os.environ.get("BIBLIO_PORT", getattr(_t, "PORT", 7432)))

# ── Per-topic data/cache/output under biblio/data/<slug>/ ─────────────────────
_ROOT = pathlib.Path(__file__).resolve().parent / "data" / BIBLIO_TOPIC
BASE_DIR = str(_ROOT)
DATA_DIR = str(_ROOT / "data")
CACHE_DIR = str(_ROOT / "cache")
OUTPUT_DIR = str(_ROOT / "output")
for _d in (DATA_DIR, CACHE_DIR, OUTPUT_DIR):
    pathlib.Path(_d).mkdir(parents=True, exist_ok=True)
