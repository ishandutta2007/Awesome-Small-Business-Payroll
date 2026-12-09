$repos = @(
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
)

foreach ($repo in $repos) {
    $response = curl -s "https://api.github.com/repos/$repo"
    $count = $response | python -c "import sys, json; data=json.load(sys.stdin); print(data.get('stargazers_count', 0))"
    Write-Host "${repo}: ${count}"
}