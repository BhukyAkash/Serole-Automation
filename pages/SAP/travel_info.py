from datetime import datetime

# pytest -s sap\test_travel.py
today = datetime.now().strftime("%d%m%Y")

#  ========= Policy Titles ==============
FDI = "AAFLD101"
OTG = "AA_OTGA_CON"
TPT = "AATPTA01"
CMG = "AATCMG01"
# =======================================

# ========= Contracts ============
travel = "Travel"
FDC = "Flight Delay/Change"
# ================================

# ======== Coverages =============
FTMSG = "Fly Thru Misconnection Service Guarantee"
otg = "On Time Guarantee"
#=================================

air_aisa = {

    "BP"    : "1000000420",
    "CC"    : "2210001629",
    "travel" : {
        "pm_id"         : "TRPLAA000000",
        "master"        : "4010000082",
        "policy_title"  : TPT,
        "ex_ref"        : today,
        "contract"      : "Travel",
        "coverage"      : FTMSG,
        "si"            : "45000",
    }
}