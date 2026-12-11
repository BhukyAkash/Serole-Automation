import requests, json

# MTPLPC000000   - Private Motorcar
# MTPLMC000000   - Motorcycle
# MTPLCV000000   - Commercial Vehicle
# PAPLPL000000   - Personal Accident

# python date_tips.py

# url = "https://tune.dev.indigit.io/dx-motor-renewal/v1/renewals/export"

url = "https://agent-uat.tuneinsurance.com/dx-motor-renewal/v1/renewals/export"

auth = "Bearer eyJhbGciOiJSUzI1NiIsInR5cCIgOiAiSldUIiwia2lkIiA6ICJac01nVmlKQXk2RXZuY2lvMEJIQlRBdnlHUTBWMHBzaUVyTGFaMWNhWTI0In0.eyJleHAiOjE3OTY5Njk4MDUsImlhdCI6MTc5Njk2ODAwNSwiYXV0aF90aW1lIjoxNzk2OTY4MDA1LCJqdGkiOiJvbnJ0YWM6MWU1YTQ1MWMtM2ViNi1iNTRkLWE4YzAtNTQ4ODk5MTFkNDIxIiwiaXNzIjoiaHR0cHM6Ly9hdXRoLWRldi5pbmRpZ2l0LmlvL3JlYWxtcy9UdW5lIiwiYXVkIjoiYWNjb3VudCIsInN1YiI6ImQyZDJhODI3LTdkMjktNGFkNi1iMmEyLTA2Y2RjYzQzYTIxNCIsInR5cCI6IkJlYXJlciIsImF6cCI6IjEwMDMiLCJzaWQiOiJmZTNQN0lPeVY2aTNSQXFhZlk0M25HbTciLCJhY3IiOiIxIiwiYWxsb3dlZC1vcmlnaW5zIjpbIioiXSwicmVhbG1fYWNjZXNzIjp7InJvbGVzIjpbIm9mZmxpbmVfYWNjZXNzIiwidW1hX2F1dGhvcml6YXRpb24iLCJkZWZhdWx0LXJvbGVzLXR1bmUiXX0sInJlc291cmNlX2FjY2VzcyI6eyJhY2NvdW50Ijp7InJvbGVzIjpbIm1hbmFnZS1hY2NvdW50IiwibWFuYWdlLWFjY291bnQtbGlua3MiLCJ2aWV3LXByb2ZpbGUiXX19LCJzY29wZSI6Im9wZW5pZCBwcm9maWxlIGVtYWlsIiwiZW1haWxfdmVyaWZpZWQiOmZhbHNlLCJuYW1lIjoic3VwcG9ydCB0ZWFtIiwicHJlZmVycmVkX3VzZXJuYW1lIjoic3VwcG9ydC50ZWFtQGdtYWlsLmNvbSIsImdpdmVuX25hbWUiOiJzdXBwb3J0IiwiZmFtaWx5X25hbWUiOiJ0ZWFtIiwiZW1haWwiOiJzdXBwb3J0LnRlYW1AZ21haWwuY29tIn0.L_CW2ALr3hfhE4Hd91H0dBIBASPHMT61_IylPlo_hK15GY8P_YyqpnxEYfovxgceVBhFR-_5JJsw4SAII-Irab7iiaUO3eGKWVwpFvmIdRwl5STwWeX0z788030IjHQ2xFTQJYdkbihEBVs0kli9JS8b5Iy6fHSrUMYHJQZbK8rfGB-XrRI_0ESlXyj1ZcV-4x4ZY7Kb4yvYZ1F2eT0xZ8IQVX9GHdSZCsPcBPBjopaKTtj8r3qVhAiojkE4wmWOgboyaByeg--9HXmY_JIKu0JIpz2QtLcsRJhIO4q_zVs3B0P7ypC3II5J6eAAT7M_dxNwLkGdLBWUEXOVBXxPkw"

headers = {
    "Content-Type"  : "application/json",
    "Cookie"        : "incap_ses_937_3203344=mpoaZlsn0V9+mNYdz+QADfu9Y2oAAAAA0rGwlaOsdXzL+CxCtf65zA==; visid_incap_3203344=fqAk7P4VQ2qpQgOEW0WCZ47LUGoAAAAAQUIPAAAAAABmSp81Kti1yUAOUZdMK+ta; visid_incap_3203354=JpzgeJ8LSGOtsp5aHozeh8XKUGoAAAAAQUIPAAAAAADBoU44+jIHpHliQVZC9hAB",
    # "client_secret" : "YXBpS2V5X0NvbmZpZ19TYWx0QDEyMzRbMTAsIC0xMjEsIDExOCwgLTUsIDcyLCAxMjEsIC05MSwgLTk2LCA1NywgMTA2LCAtMTE1LCAtMSwgLTEyMSwgODUsIDExNSwgLTE0XQ",
    "client_secret" : "YXBpS2V5X0NvbmZpZ19TYWx0QDEyMzRbNjksIC03MywgMTAzLCA0NSwgMTEzLCAtMjYsIDM0LCAtMTA0LCA5NSwgLTU3LCAxMjMsIDgzLCAzOSwgLTk0LCA2MywgMjJd",
    # "Client_Id"     : "tips-cd-integration",
    "client_id"     : "pqmuser"
    # "Authorization" : auth
}
payload = {
    "fromDate": "2026-12-11",
    "toDate": "2026-12-12",
    # "pmId": "MTPLPC000000"
}

response = requests.post(
    url,
    headers=headers,
    json=payload
)

print("Status Code:", response.status_code)

with open("Date_response.json", "w", encoding="utf-8") as file:
    json.dump(response.json(), file, indent=4)

print("Response saved to response.json")