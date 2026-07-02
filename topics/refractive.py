"""Topic config: Refractive Surgery Bibliometrics (auto-extracted; edit freely)."""
PROJECT_NAME = 'Refractive Surgery Bibliometrics'
PROJECT_VERSION = '1.0.0'
SLUG = 'refractive'
PORT = 7434
ALL_TIME_START = 1988
END_YEAR = 2026
ANALYSIS_PERIODS = [['all_time', 1988, 2026], ['last_25yr', 2002, 2026], ['last_20yr', 2007, 2026], ['last_15yr', 2012, 2026], ['last_10yr', 2017, 2026], ['last_5yr', 2022, 2026]]
MIN_KEYWORD_FREQ = 20
MIN_COOCCURRENCE = 20
MIN_AUTHOR_PUBS = 3
TOP_N_AUTHORS = 25
TOP_N_COUNTRIES = 20
TOP_N_JOURNALS = 20
TOP_N_KEYWORDS = 25
TOP_N_INSTITUTIONS = 20
PUBMED_QUERY = '("laser in situ keratomileusis"[tiab] OR "LASIK"[tiab] OR "photorefractive keratectomy"[tiab] OR "PRK"[tiab] OR "LASEK"[tiab] OR "laser epithelial keratomileusis"[tiab] OR "small incision lenticule extraction"[tiab] OR "ReLEx SMILE"[tiab] OR "ReLEx"[tiab] OR "transepithelial PRK"[tiab] OR "TransPRK"[tiab] OR "laser vision correction"[tiab] OR "corneal refractive surgery"[tiab] OR "laser refractive surgery"[tiab] OR "excimer laser"[tiab] OR "femtosecond LASIK"[tiab] OR "PRESBYOND"[tiab] OR "presbyLASIK"[tiab] OR "wavefront-guided"[tiab] OR "wavefront guided"[tiab] OR "topography-guided"[tiab] OR "topography guided"[tiab]) AND ("cornea"[tiab] OR "corneal"[tiab] OR "myopia"[tiab] OR "myopic"[tiab] OR "hyperopia"[tiab] OR "hyperopic"[tiab] OR "astigmatism"[tiab] OR "astigmatic"[tiab] OR "ametropia"[tiab] OR "refractive error"[tiab] OR "refractive outcome"[tiab] OR "visual acuity"[tiab]) NOT ("cataract"[tiab] OR "phacoemulsification"[tiab] OR "intraocular lens"[tiab] OR "IOL"[tiab] OR "phakic intraocular"[tiab] OR "orthokeratology"[tiab] OR "ortho-k"[tiab] OR "contact lens wear"[tiab]) AND ("1988/01/01"[PDAT] : "2026/12/31"[PDAT])'
