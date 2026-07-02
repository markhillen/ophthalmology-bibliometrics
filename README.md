# biblio — one engine, many therapy areas

A single bibliometrics engine (PubMed corpus + OpenAlex hybrid enrichment)
that runs any ophthalmology — or other — therapy area from a small config file.
Replaces the previous per-topic copies (`cxl_biblio`, `kc_biblio`, `rs_biblio`),
which remain as backups.

## Run an existing topic

```bash
python3 run.py list                 # cxl, keratoconus, refractive
python3 run.py cxl gui              # local web GUI (auto-opens browser)
python3 run.py keratoconus analyze --skip-fetch --skip-citations --use-openalex
```

Modes: `gui` (interactive) · `analyze` (CLI pipeline, forwards flags to the
engine) · `enrich` (OpenAlex lookup). Each topic keeps its own cache and output
under `data/<topic>/`.

> **First run:** a fresh clone ships no dataset — build one per topic with the
> *Full refresh* commands below (or `run.py <topic> analyze --refresh`), then the
> GUI loads instantly from that topic's cache.


## Full refresh for a topic (fresh data)

```bash
export NCBI_API_KEY=xxxxxxxx
python3 run.py keratoconus analyze --api-key $NCBI_API_KEY --refresh --skip-citations --skip-viz
python3 run.py keratoconus enrich                     # OpenAlex (country/ROR + citations)
python3 run.py keratoconus analyze --skip-fetch --skip-citations --use-openalex
```

The hybrid (`--use-openalex`) uses PubMed for the corpus, OpenAlex/ROR for
country + institution + citations, and keeps the curated author disambiguation.

## Add a NEW therapy area (≈2 minutes)

Copy a file in `topics/` and edit four things:

```python
# topics/dryeye.py
PROJECT_NAME = "Dry Eye Disease Bibliometrics"
SLUG = "dryeye"
PORT = 7435
ALL_TIME_START = 1980
END_YEAR = 2026
ANALYSIS_PERIODS = [("all_time", ALL_TIME_START, END_YEAR),
                    ("last_10yr", 2017, 2026), ("last_5yr", 2022, 2026)]
MIN_KEYWORD_FREQ = 15; MIN_COOCCURRENCE = 15; MIN_AUTHOR_PUBS = 3
TOP_N_AUTHORS = 25; TOP_N_COUNTRIES = 20; TOP_N_JOURNALS = 20
TOP_N_KEYWORDS = 25; TOP_N_INSTITUTIONS = 20
PUBMED_QUERY = '("dry eye"[tiab] OR "keratoconjunctivitis sicca"[MeSH Terms]) AND ...'
```

Then: `python3 run.py dryeye analyze --api-key $NCBI_API_KEY --refresh --skip-citations`.
Nothing else to write — the engine, GUI, figures, tables, and OpenAlex hybrid
are shared.

## Layout

```
biblio/
  run.py                 launcher (topic + mode)
  config.py              loader — picks topics/<BIBLIO_TOPIC>.py, sets paths
  topics/<slug>.py       per-topic settings (query, dates, thresholds)  ← the only thing you edit
  *.py                   shared engine (fetch, disambiguate, geo, analyze,
                         openalex_enrich/integrate, periods, report, visualize, gui)
  data/<slug>/{cache,output}
```

Security/robustness (from the per-topic version) carry over: GUI binds to
127.0.0.1 only, auto-selects a free port, no shell-out, API key never sent to
the browser.
