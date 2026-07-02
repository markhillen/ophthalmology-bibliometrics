"""Topic config: Keratoconus Bibliometrics (auto-extracted; edit freely)."""
PROJECT_NAME = 'Keratoconus Bibliometrics'
PROJECT_VERSION = '1.0.0'
SLUG = 'keratoconus'
PORT = 7433
ALL_TIME_START = 1950
END_YEAR = 2026
ANALYSIS_PERIODS = [['all_time', 1950, 2026], ['last_25yr', 2002, 2026], ['last_20yr', 2007, 2026], ['last_15yr', 2012, 2026], ['last_10yr', 2017, 2026], ['last_5yr', 2022, 2026]]
MIN_KEYWORD_FREQ = 10
MIN_COOCCURRENCE = 10
MIN_AUTHOR_PUBS = 3
TOP_N_AUTHORS = 25
TOP_N_COUNTRIES = 20
TOP_N_JOURNALS = 20
TOP_N_KEYWORDS = 25
TOP_N_INSTITUTIONS = 20
PUBMED_QUERY = '("keratoconus"[tiab] OR "keratoconus"[MeSH Terms] OR "corneal ectasia"[tiab] OR "keratectasia"[tiab] OR "pellucid marginal degeneration"[tiab] OR "pellucid marginal corneal degeneration"[tiab] OR "posterior keratoconus"[tiab] OR "forme fruste keratoconus"[tiab] OR "ectatic corneal disease"[tiab] OR "corneal ectatic disease"[tiab]) NOT ("cartilage"[tiab] OR "polymer"[tiab] OR "hydrogel"[tiab] OR "scaffold"[tiab] OR "tissue engineering"[tiab] OR "bone"[tiab] OR "dental"[tiab]) AND ("1950/01/01"[PDAT] : "2026/12/31"[PDAT])'
