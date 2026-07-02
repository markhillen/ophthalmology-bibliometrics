"""Topic config: CXL Bibliometrics (auto-extracted; edit freely)."""
PROJECT_NAME = 'CXL Bibliometrics'
PROJECT_VERSION = '2.0.0'
SLUG = 'cxl'
PORT = 7432
ALL_TIME_START = 2001
END_YEAR = 2025
ANALYSIS_PERIODS = [['all_time', 2001, 2025], ['last_20yr', 2006, 2025], ['last_15yr', 2011, 2025], ['last_10yr', 2016, 2025], ['last_5yr', 2021, 2025], ['last_3yr', 2023, 2025], ['decade_2011_20', 2011, 2020], ['decade_2001_10', 2001, 2010]]
MIN_KEYWORD_FREQ = 5
MIN_COOCCURRENCE = 3
MIN_AUTHOR_PUBS = 3
TOP_N_AUTHORS = 30
TOP_N_COUNTRIES = 20
TOP_N_JOURNALS = 20
TOP_N_KEYWORDS = 50
TOP_N_INSTITUTIONS = 20
PUBMED_QUERY = '("corneal cross-linking"[tiab] OR "corneal crosslinking"[tiab] OR "corneal collagen cross-linking"[tiab] OR "corneal collagen crosslinking"[tiab] OR "collagen cross-linking"[tiab] OR "collagen crosslinking"[tiab] OR "riboflavin ultraviolet"[tiab] OR "riboflavin/UVA"[tiab] OR "KXL"[tiab] OR "C3-R"[tiab] OR "PACK-CXL"[tiab] OR "Corneal Cross-Linking"[MeSH Terms]) AND ("cornea"[tiab] OR "corneal"[tiab] OR "keratoconus"[tiab] OR "ectasia"[tiab] OR "keratitis"[tiab] OR "keratectasia"[tiab] OR "cornea"[MeSH Terms] OR "keratoconus"[MeSH Terms]) NOT ("cartilage"[tiab] OR "dental"[tiab] OR "bone"[tiab] OR "skin"[tiab] OR "aorta"[tiab] OR "artery"[tiab] OR "arterial"[tiab] OR "hydrogel"[tiab] OR "polymer"[tiab] OR "scaffold"[tiab] OR "tissue engineering"[tiab] OR "wound healing"[tiab]) AND ("2001/01/01"[PDAT] : "2025/12/31"[PDAT])'
