from datetime import datetime

OTG     = "On-Time Guarantee"
CFAR    = "Cancellation for any Reason (CFAR)"
CRE     = "Car Rental Excess"
FTMSG   = "Fly Thru Misconnection Service Guarantee"
TI      = "Travel Inconvenience"
FC      = "Family & Child Protection"

# pytest -s sap\test_travel.py

today = datetime.now().strftime("%d%m%Y")

air_aisa = {

    "BP"    : "1000025327",
    "CC"    : "2210000540",       # 2210001238
    "travel" : {
        "masterPolicy"  : "4010000194", # ["4010000194", "4010000195", "4010000196", "4010000197"],
        "pm_id"         : "TRPLAA000000",
        "ex_ref"        : today,
        "contract"      : "Travel",
        "policy_title"  : {
            "Travel"    : "Flight Delay Insurance",
            "Flight Delay/Change": "Custom",
        },
        "coverage"      : {
            "Travel"    : [OTG, TI, FC],
            "Flight Delay/Change": [FTMSG],
        },
        "si"            : "45000",
        "destination"   : "Domestic",
        "trip"          : "One Way",
        "manual_prem": {
            TI: "1000",
            OTG: "800",
            CRE: "500",
            FC: "1000",
            FTMSG: "1200",
        },
    }
}