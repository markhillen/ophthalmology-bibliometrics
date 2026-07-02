#!/usr/bin/env python3
"""
run.py — one launcher for every therapy area.
=============================================
    python3 run.py <topic> gui                 # launch the local web GUI
    python3 run.py <topic> analyze [args…]     # run the CLI pipeline (main.py)
    python3 run.py <topic> enrich              # OpenAlex enrichment
    python3 run.py list                        # list available topics

Examples:
    python3 run.py cxl gui
    python3 run.py keratoconus analyze --api-key $NCBI_API_KEY --refresh --skip-citations
    python3 run.py keratoconus enrich
    python3 run.py keratoconus analyze --skip-fetch --skip-citations --use-openalex

Everything else (engine code, caches, outputs) is shared/segregated per topic.
"""
import os
import pathlib
import runpy
import sys

HERE = pathlib.Path(__file__).resolve().parent
TOPICS = sorted(p.stem for p in (HERE / "topics").glob("*.py") if p.stem != "__init__")


def _fail(msg):
    print(msg)
    print(f"Available topics: {', '.join(TOPICS)}")
    sys.exit(1)


def main():
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        print(f"Topics: {', '.join(TOPICS)}")
        return
    if sys.argv[1] == "list":
        for t in TOPICS:
            print(" ", t)
        return

    topic = sys.argv[1]
    if topic not in TOPICS:
        _fail(f"Unknown topic '{topic}'.")
    mode = sys.argv[2] if len(sys.argv) > 2 else "gui"

    os.environ["BIBLIO_TOPIC"] = topic
    sys.path.insert(0, str(HERE))

    script = {"gui": "gui.py", "analyze": "main.py", "enrich": "openalex_enrich.py"}.get(mode)
    if not script:
        _fail(f"Unknown mode '{mode}'. Use gui | analyze | enrich.")

    # hand remaining args to the target script as its argv
    sys.argv = [script] + sys.argv[3:]
    runpy.run_path(str(HERE / script), run_name="__main__")


if __name__ == "__main__":
    main()
