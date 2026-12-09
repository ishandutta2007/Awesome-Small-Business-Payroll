import requests
import json
import time

repos = [
    "frappe/hrms",
    "odoo/odoo",
    "horilla/horilla",
    "openhrms/openhrms",
    "orangehrm/orangehrm",
    "gamonoid/icehrm",
    "sentrifugo/sentrifugo",
    "Dolibarr/dolibarr",
    "erp5/erp5",
    "akaunting/akaunting",
    "bigcapital/bigcapital",
    "kimai/kimai",
    "solidtime/solidtime",
    "jorani/jorani",
    "policyengine/policyengine",
    "openfisca/openfisca",
    "Kozea/WeasyPrint",
    "docuseal/docuseal",
    "formancehq/ledger",
    "n8n-io/n8n",
    "Gnucash/gnucash",
    "beancount/beancount",
    "gristlabs/grist",
    "paperless-ngx/paperless-ngx",
    "goauthentik/authentik"
]

results = {}
for repo in repos:
    try:
        url = f"https://api.github.com/repos/{repo}"
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            data = response.json()
            stars = data.get('stargazers_count', 0)
            results[repo] = stars
            print(f"{repo}: {stars}")
        else:
            print(f"{repo}: ERROR {response.status_code}")
    except Exception as e:
        print(f"{repo}: ERROR {e}")
    time.sleep(0.5)

print("\n--- JSON OUTPUT ---")
print(json.dumps(results, indent=2))