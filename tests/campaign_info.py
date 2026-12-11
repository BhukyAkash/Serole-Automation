# pytest -s test_uw.py

# ===== POLICY TITLES =====
C   = "Custom"
FT  = "Air Asia Fly-Thru"
OTG = "On-Time Guarantee"
OTP = "On-Time Performance"
FCP = "Flight Change Protection"

# ===== POLICY TYPES ========
camp = "Campaign"
cl = "Contractual Liability"

# ===== CONTRACTS =======
Travel = "Travel"
FDC = "Flight Delay/Change"

# ===== Declaration Method =====
eoc     = "End of Campaign"
month   = "Monthly"
quarter = "Quarterly"

# ===== Premium Method ======
lol      = "Limit of Liability"
traveler = "Rate per Traveller/Trip"
ff       = "% of Fare"


campaign = {

    "CPBP"  : "1*843",
    "BP"    : "1000029023",
    "type"       : camp,
    "title"      : FCP,
    "coi"        : False,
    "contract"   : FDC,
    "camp_start" : "20.11.2026",
    "declaration": eoc,
    "prem_method": traveler,
    "si"             : "80000",
    "no of traveler" : "100",
    "Flight fare"    : "500",
    "Rate"           : "10"

}

# ================== INDIVIDUAL ========
travel  = "Travel"
tso     = "Travel Safe Outbound"
tp      = "Travel Pass"
tti     = "Tune Travel Insurance"
tpte    = "Tune Protect Travel Easy"
tpp     = "Travel Pass+"
tptc    = "Tune Protect Travel Comprehensive"

# ---- Route Types ---
INT = "International"
DOM = "Domestic"
INB = "Inbound"

# ---- Allowed route types per policy title ----
ROUTES_BY_TITLE = {
    tti:  [INT],
    tso:  [INT],
    tp:   [INB],
    tpp:  [INB],
    tpte: [INT, DOM],
    tptc: [INT, DOM],
}

individual = {
    "ind_title" : tp,
    "plan_type" : "Gold",
    "area"      : "Asia Pacific",  # "Worldwide"
    "trip_type" : "One Way"
}
