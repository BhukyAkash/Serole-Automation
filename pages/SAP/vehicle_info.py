import os, random
from datetime import datetime
from openpyxl import load_workbook

excel_path = os.path.join(os.path.dirname(__file__), "BP Test Data.xlsx")
wb = load_workbook(excel_path)

sheet_pc = wb["PC"]
sheet_mc = wb["MC"]
sheet_cv = wb["CV"]

# pytest -s SAP\test_motor.py::test_pc
# pytest -s SAP\test_motor.py::test_mc
# pytest -s SAP\test_motor.py::test_cv
# --- PC Test Data ----
cell_pc = 56
# --- MC Test Data ---- 
cell_mc = 5
# --- CV Test Data ---- 
cell_cv = 21

comp = "Comprehensive"
tpft = "Third Party Fire & Theft"
tpl  = "Third Party Liability"

today = datetime.now().strftime("%d.%m.%y")

info = {
    "BP_PC" : sheet_pc.cell(row=cell_pc, column=3).value,
    "BP_MC" : sheet_mc.cell(row=cell_mc, column=3).value,
    "BP_CV" : sheet_cv.cell(row=cell_cv, column=3).value,
    "CC"    : "2210001629",         # "2210001565", "2210001629"  "2210000963"
    "date"  : "15.12.2025",         # "01.04.2025"

    "MC" : {
        "pm_id"         : "MTPLMC000000",
        "vehicle_no"    : f"UATMC{random.randint(5000, 6000)}",  # sheet_mc.cell(row=cell_mc, column=1).value
        "coverage_type" : comp,
        # "covpac"        : comp,
        "si"            : "10000"
    },

    "PC" : {
        "pm_id"         : "MTPLPC000000",
        "vehicle_no"    : sheet_pc.cell(row=cell_pc, column=1).value, # f"UATPC{random.randint(5000, 6000)}", # 
        "si"            : "45000",
        "coverage_type" : comp,
        # "covpac"        : comp,
        },

    "CV" : {
        "pm_id"         : "MTPLCV000000",
        "vehicle_no"    : "PQO1234", # sheet_cv.cell(row=cell_cv, column=1).value,
        "si"            : "10000",  
        "coverage_type" : comp,
        "covpac"        : comp,
        "mpa"           : False,
        },

    "cv_risk" : {
            "veh_use"       : "023",
            "veh_class"     : "005",
            "year"          : "2020",
            "chasis"        : f"Chasiss{random.randint(10000, 10000)}",
            "engine"        : f"Enigne{random.randint(10000, 10000)}",
            "make"          : "006",   # 006
            "model"         : "002",   # 001
            "load_capacity" : "200",
            "carriage_goods": "Animal Cages", # General Cargo, Waste
            },
}


def get_vehicle_info(vehicle_type: str) -> dict:
    if vehicle_type not in info:
        raise KeyError(
            f"Vehicle type '{vehicle_type}' not found. "
            f"Valid types: {list(info.keys())}"
        )
    return info[vehicle_type]
