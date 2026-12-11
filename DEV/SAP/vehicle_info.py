from datetime import datetime
import random

comp = "Comprehensive"
tpft = "Third Party Fire & Theft"
tpl  = "Third Party Liability"
# pytest -s SAP\test_motor.py::test_pc
# pytest -s SAP\test_motor.py::test_mc

today = datetime.now().strftime("%d.%m.%y")

info = {
    "BP"    : "1000021351",    # "1000025326"    "1000025327"  TFS - Ind-1000024551  Org-1000024653
    "CC"    : "2210001238",    # "2210000540"    "2210001267"   "2210001238"
    "date"  : "25.12.2025",     #"15.09.2025",

    "MC" : {
        "pm_id"         : "MTPLMC000000",
        "vehicle_no"    : f"DEVMC{random.randint(1000, 9999)}",
        "coverage_type" : comp,
        "covpac"        : comp,
        "si"            : "10000"
    },

    "PC" : {
        "pm_id"         : "MTPLPC000000",
        "vehicle_no"    : f"DEVPC{random.randint(1000, 9999)}",
        "si"            : "40000",
        "coverage_type" : comp,
        "covpac"        : comp
        }
}

def get_vehicle_info(vehicle_type: str) -> dict:
    if vehicle_type not in info:
        raise KeyError(
            f"Vehicle type '{vehicle_type}' not found. "
            f"Valid types: {list(info.keys())}"
        )
    return info[vehicle_type]
